---
titulo: Arquitectura del sistema
tipo: sistema
estado: propuesta
tags: [arquitectura, stack, supabase]
---
Dos piezas, igual que operaría en la vida real:

```
[Cámara + Jetson Nano]  →  Supabase  →  [Plataforma web]
  nodo de campo:           guarda,       centro de mando:
  mide la vibración        compara,      mapa, alertas e
  en el lugar              avisa         informe de Claude
```

- Nodo de campo: [[nodo-jetson]]
- Centro de mando: [[plataforma-web]]
- Comparación y diagnóstico: [[diagnostico-claude]]

## Flujo de datos (código actual)
1. **Medición** → una frecuencia dominante (Hz). Hoy hay dos implementaciones que **no comparten código**: [[codigo-vibra]] (Python, con compensación de cámara) y [[codigo-web-hackaton]] (JS en navegador, sin compensación).
2. **Registro:** fila en la tabla `analisis` (`edificio_id`, `frecuencia`, `amplitud`, `es_base`) y opcionalmente el video en el bucket `videos`.
3. **Diagnóstico:** Edge Function `diagnostico` → [[diagnostico-claude]].
4. **Tablero:** `mapa.html` (Leaflet) carga `analisis` y se suscribe por Realtime.

## Stack
- **Jetson Nano:** Python, OpenCV (seguimiento Lucas-Kanade), NumPy (FFT). Jetson Nano original → JetPack 4.x, Python 3.6 (sin dataclasses, sin walrus).
- **Supabase:** base de datos, Storage (clips), Realtime (mapa en vivo), Edge Functions (llamada a Claude).
- **Claude:** interpretación y redacción de diagnósticos e informes.
- **Web:** mapa (Leaflet) + tablero.
