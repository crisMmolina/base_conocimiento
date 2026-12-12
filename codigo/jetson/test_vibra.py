"""Prueba sin cámara: edificio a 4.2 Hz + cámara temblando a 1.3 Hz y 9 Hz.
La medición compensada debe dar ~4.2 Hz aunque la cámara se mueva más que el edificio."""
import numpy as np
from vibra import camera_motion, apply_affine, analyze

rng = np.random.default_rng(1)
fps, secs = 30.0, 12
t = np.arange(int(fps * secs)) / fps + rng.normal(0, 0.002, int(fps * secs))
f_edif = 4.2

floors0 = np.array([[300, 400], [300, 300], [300, 200]], float)    # base, piso 1, piso 2
refs0 = np.array([[80, 450], [520, 460], [100, 60], [540, 70]], float)
amp_floor = np.array([0.0, 0.6, 1.2])                               # px (base fija)

# movimiento de cámara: traslación + rotación pequeña, MÁS grande que el del edificio
cam_dx = 3.0 * np.sin(2 * np.pi * 1.3 * t) + 1.5 * np.sin(2 * np.pi * 9.0 * t)
cam_dy = 2.0 * np.sin(2 * np.pi * 0.8 * t)
cam_rot = 0.004 * np.sin(2 * np.pi * 1.1 * t)

raw, comp, refmot = [], [], []
for k, tk in enumerate(t):
    c, s = np.cos(cam_rot[k]), np.sin(cam_rot[k])
    R = np.array([[c, -s], [s, c]])
    shift = np.array([cam_dx[k], cam_dy[k]])
    center = np.array([320, 240])
    move = lambda p: (p - center) @ R.T + center + shift
    fl = floors0.copy()
    fl[:, 0] += amp_floor * np.sin(2 * np.pi * f_edif * tk)
    fl_img = move(fl) + rng.normal(0, 0.05, fl.shape)
    rf_img = move(refs0) + rng.normal(0, 0.05, refs0.shape)
    M = camera_motion(refs0, rf_img)
    raw.append(fl_img)
    comp.append(apply_affine(M, fl_img))
    refmot.append(np.median(rf_img - refs0, axis=0))

res = analyze(t, np.array(raw), np.array(comp), axis=0, ref_motion=np.array(refmot))
for p in res["pisos"]:
    print(p)
print("cámara:", res["camara"])
print("frecuencia edificio:", res["frecuencia"])
assert abs(res["frecuencia"] - f_edif) < 0.05, "compensación falló"
assert abs(res["pisos"][2]["hz_crudo"] - f_edif) > 0.5, "el crudo debería estar contaminado"
print("OK: compensación funciona")
