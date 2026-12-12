---
titulo: Web + Supabase (versión del hackatón)
tipo: codigo
estado: pendiente
tags: [web, supabase, js]
---
⚠️ No probada con backend real.
- `web/index.html`: análisis de video en el navegador (template matching + FFT), sube a Supabase, invoca la función.
- `web/mapa.html`: mapa CDMX (Leaflet) con Realtime + lista de prioridad.
- `supabase/schema.sql`: tablas `edificios`, `analisis`, RLS abierta (solo demo), realtime, bucket `videos`, 4 edificios simulados.
- `supabase/functions/diagnostico/index.ts`: ver [[diagnostico-claude]].

**Falta / pendiente:**
- Reutilizar Supabase + mapa como plataforma web del nodo Jetson (el nodo inserta en `analisis`) → [[plataforma-web]].
- Agregar a la ficha: frecuencias por piso, movimiento de cámara detectado, gráfica antes/después.
- Informe para Protección Civil generado por Claude (lista priorizada).
- Probar extremo a extremo con Supabase real.
