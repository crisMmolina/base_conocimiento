---
titulo: Plataforma web (centro de mando)
tipo: sistema
estado: pendiente
tags: [web, mapa, leaflet]
---
Pensada para Protección Civil / C5 (pantallas grandes, no celular):
- **Mapa de CDMX** con edificios por color, en tiempo real.
- **Ficha de cada edificio:** frecuencia base, historial, gráfica antes/después, video.
- **Alerta post-sismo:** "estos edificios cambiaron, revísalos en este orden".
- **Informe de Claude:** reporte listo para Protección Civil con prioridades y recomendaciones.

## Semáforo de riesgo (propuesta actual)
Se compara cada medición contra la línea base del edificio sano:
- 🔴 **Rojo:** la frecuencia bajó más de 15%.
- 🟡 **Amarillo:** bajó entre 5% y 15%.
- 🟢 **Verde:** bajó menos de 5%, o aún no hay línea base.

Claude convierte ese cambio en un diagnóstico en lenguaje claro, siempre como tamizaje ([[limites]]).

Avance: [[estado-prototipo]]. Posible evolución 3D: [[simulador-sismos]].
