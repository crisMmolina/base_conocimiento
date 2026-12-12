---
titulo: vibra.py — núcleo de análisis
tipo: codigo
estado: probado
tags: [python, opencv, fft, jetson]
---
`codigo/jetson/vibra.py` — ✅ probado en simulación. Compatible con Python 3.6 (Jetson Nano). Funciones:
- `track()` — seguimiento de puntos con Lucas-Kanade + verificación hacia atrás.
- `camera_motion()` — estima el movimiento de la cámara con puntos de referencia fijos (1–2 pts: traslación; 3+: afín parcial).
- `apply_affine()` — resta ese movimiento a los puntos de los pisos.
- `dominant_frequency()` — re-muestreo uniforme, quitar tendencia, Hann, FFT con relleno de ceros, pico interpolado.
- `analyze()` — frecuencia por piso (cruda, compensada, relativa a la base) + frecuencia/amplitud de la cámara.

`test_vibra.py`: edificio a 4.2 Hz, cámara moviéndose más que el edificio (1.3 Hz + 9 Hz + rotación). Resultado: crudo = 1.3 Hz (contaminado por la cámara), compensado y relativo = 4.20 Hz. ✅

Implementa las capas 2 y 3 de [[camara-tiembla]]. Siguiente paso: [[codigo-node-py]].
