# Estado técnico

## Pulso Urbano

### `codigo/jetson/vibra.py` — núcleo de análisis ✅ probado (simulación)
Compatible con Python 3.6 (Jetson Nano). Funciones:
- `track()` — seguimiento de puntos con Lucas-Kanade + verificación hacia atrás.
- `camera_motion()` — estima el movimiento de la cámara con puntos de referencia fijos (1–2 pts: traslación; 3+: afín parcial).
- `apply_affine()` — resta ese movimiento a los puntos de los pisos.
- `dominant_frequency()` — re-muestreo uniforme, quitar tendencia, Hann, FFT con relleno de ceros, pico interpolado.
- `analyze()` — frecuencia por piso (cruda, compensada, relativa a la base) + frecuencia/amplitud de la cámara.

`test_vibra.py`: edificio a 4.2 Hz, cámara moviéndose más que el edificio (1.3 Hz + 9 Hz + rotación). Resultado: crudo = 1.3 Hz (contaminado por la cámara), compensado y relativo = 4.20 Hz. ✅

**Falta:** `node.py` — programa en vivo (cámara CSI/USB o archivo de video, seleccionar puntos de piso y de referencia con clics, vista en vivo con gráfica cruda vs compensada, tecla para línea base / medir, envío a Supabase). Probar en la Nano real.

### `codigo/web/` + `codigo/supabase/` — versión del hackatón ⚠️ no probada con backend real
- `web/index.html`: análisis de video en el navegador (template matching + FFT), sube a Supabase, invoca la función.
- `web/mapa.html`: mapa CDMX (Leaflet) con Realtime + lista de prioridad.
- `supabase/schema.sql`: tablas `edificios`, `analisis`, RLS abierta (solo demo), realtime, bucket `videos`, 4 edificios simulados.
- `supabase/functions/diagnostico/index.ts`: compara contra línea base y pide a Claude riesgo (verde/amarillo/rojo) + diagnóstico.

Reglas de riesgo actuales: caída >15% rojo; 5–15% amarillo; <5% o sin base verde.

**Falta / pendiente:**
- Reutilizar Supabase + mapa como **plataforma web** del nodo Jetson (el nodo inserta en `analisis`).
- Agregar a la ficha: frecuencias por piso, movimiento de cámara detectado, gráfica antes/después.
- Informe para Protección Civil generado por Claude (lista priorizada).
- Probar extremo a extremo con Supabase real.

