"""Núcleo de análisis de Pulso Urbano (compatible con Python 3.6 / Jetson Nano).

Ideas clave:
  1. Puntos de PISO: se siguen para medir la vibración del edificio.
  2. Puntos de REFERENCIA (fijos: suelo, base, edificio lejano): si "se mueven"
     en la imagen, es la cámara. Se estima ese movimiento y se le resta a los pisos.
  3. Movimiento RELATIVO entre pisos (piso_i - piso_base): el movimiento de la
     cámara afecta a todos por igual y se cancela.
  4. FFT -> frecuencia dominante de cada piso. Si el edificio se daña, baja.
"""
import numpy as np
import cv2


# ---------------------------------------------------------------- seguimiento
LK = dict(winSize=(21, 21), maxLevel=3,
          criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))


def track(prev_gray, gray, pts):
    """Sigue puntos con Lucas-Kanade (rápido en la Nano). pts: (N,2) float32."""
    if len(pts) == 0:
        return pts, np.ones(0, bool)
    p0 = pts.reshape(-1, 1, 2).astype(np.float32)
    p1, st, _ = cv2.calcOpticalFlowPyrLK(prev_gray, gray, p0, None, **LK)
    # verificación hacia atrás: descarta puntos que se "pierden"
    p0r, st2, _ = cv2.calcOpticalFlowPyrLK(gray, prev_gray, p1, None, **LK)
    err = np.abs(p0 - p0r).reshape(-1, 2).max(axis=1)
    ok = (st.ravel() == 1) & (st2.ravel() == 1) & (err < 1.0)
    return p1.reshape(-1, 2), ok


# ------------------------------------------------------ movimiento de cámara
def camera_motion(ref0, ref_now):
    """Estima el movimiento de la cámara a partir de los puntos fijos.

    Devuelve una matriz afín 2x3 que lleva coordenadas ACTUALES a las del
    primer frame (la inversa del movimiento de cámara), o None si no hay refs.
      - 1-2 puntos: solo traslación (mediana)
      - 3+ puntos: traslación + rotación + escala (estimateAffinePartial2D)
    """
    n = len(ref0)
    if n == 0:
        return None
    if n < 3:
        d = np.median(ref0 - ref_now, axis=0)
        return np.array([[1, 0, d[0]], [0, 1, d[1]]], np.float64)
    M, _ = cv2.estimateAffinePartial2D(ref_now.reshape(-1, 1, 2), ref0.reshape(-1, 1, 2))
    if M is None:
        d = np.median(ref0 - ref_now, axis=0)
        M = np.array([[1, 0, d[0]], [0, 1, d[1]]], np.float64)
    return M


def apply_affine(M, pts):
    if M is None:
        return pts
    return pts @ M[:, :2].T + M[:, 2]


# ----------------------------------------------------------------- espectro
def dominant_frequency(t, x, fmin=0.3, fmax=None, pad=8192):
    """Frecuencia dominante de una señal muestreada irregularmente.

    Re-muestrea uniforme, quita tendencia, ventana Hann, FFT con relleno de ceros
    e interpola el pico (parabólico) para precisión sub-bin.
    Devuelve (f_pico, amplitud, freqs, amps, fs).
    """
    t = np.asarray(t, float)
    x = np.asarray(x, float)
    if len(t) < 16:
        return None
    dt = np.diff(t)
    dt = dt[dt > 0]
    fs = 1.0 / np.median(dt)
    n = int((t[-1] - t[0]) * fs)
    if n < 16:
        return None
    tu = t[0] + np.arange(n) / fs
    xu = np.interp(tu, t, x)
    xu = xu - np.polyval(np.polyfit(np.arange(n), xu, 1), np.arange(n))
    xu = xu * np.hanning(n)
    m = max(pad, n)
    spec = np.abs(np.fft.rfft(xu, m)) * 2.0 / n
    freqs = np.fft.rfftfreq(m, 1.0 / fs)
    fmax = fmax or fs / 2.0
    band = (freqs >= fmin) & (freqs <= fmax)
    if not band.any():
        return None
    idx = np.where(band)[0]
    k = idx[np.argmax(spec[idx])]
    f = freqs[k]
    if 0 < k < len(spec) - 1:
        a, b, c = spec[k - 1], spec[k], spec[k + 1]
        den = a - 2 * b + c
        if den != 0:
            f = f + 0.5 * (a - c) / den * (freqs[1] - freqs[0])
    return f, spec[k], freqs[band], spec[band], fs


# ------------------------------------------------------------------- análisis
def analyze(t, floors_raw, floors_comp, axis=0, ref_motion=None):
    """Análisis completo de una ventana.

    floors_raw / floors_comp: arrays (T, N, 2) con posición de cada piso por frame.
    axis: 0 = horizontal (x), 1 = vertical (y).
    Devuelve dict con frecuencias por piso (crudo, compensado, relativo a la base)
    y la frecuencia/amplitud del movimiento de cámara.
    """
    out = {"pisos": [], "fs": None}
    T, N, _ = floors_comp.shape
    for i in range(N):
        raw = dominant_frequency(t, floors_raw[:, i, axis])
        comp = dominant_frequency(t, floors_comp[:, i, axis])
        rel = None
        if i > 0:
            rel = dominant_frequency(t, floors_comp[:, i, axis] - floors_comp[:, 0, axis])
        out["pisos"].append({
            "piso": i,
            "hz_crudo": round(float(raw[0]), 3) if raw else None,
            "hz": round(float(comp[0]), 3) if comp else None,
            "amp_px": round(float(np.std(floors_comp[:, i, axis])), 3),
            "hz_relativo": round(float(rel[0]), 3) if rel else None,
        })
        if comp:
            out["fs"] = round(float(comp[4]), 2)
    if ref_motion is not None and len(ref_motion):
        cam = dominant_frequency(t, ref_motion[:, axis])
        out["camara"] = {
            "hz": round(float(cam[0]), 3) if cam else None,
            "amp_px": round(float(np.std(ref_motion[:, axis])), 3),
        }
    # frecuencia del edificio: la del piso más alto (mayor amplitud), preferir relativa
    top = out["pisos"][-1] if out["pisos"] else None
    out["frecuencia"] = (top["hz_relativo"] or top["hz"]) if top else None
    return out
