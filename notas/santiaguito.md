---
titulo: Referencia: santiaguito.cl
tipo: recurso
estado: referencia
tags: [referencia, visualizacion, santiago]
---
## Qué es
- Proyecto del equipo 14 de Platanus Hack 26 (Santiago, noviembre de 2026), track Simulaciones. Repositorio: https://github.com/platanus-hack/platanus-hack-26-cl-team-14
- Haces una pregunta en un chat ("¿qué pasaría si intercambiamos el MUT y el Estadio Monumental?"). Claude la traduce a un escenario, un motor la calcula y una maqueta 3D de Santiago muestra el resultado con subtítulos.
- En la grabación de su demo, el Estadio Monumental aparece en Tobalaba con subtítulos como "Día hábil · 14:00".
- **No usa un mapa web** (al principio se supuso por error que era Mapbox): el visor es un motor de videojuego (Bevy, en Rust) con versión de navegador.
- El repositorio **no tiene licencia**: se puede estudiar, pero no copiar. Solo la parte del estilo de tinta (port de Ink Studio, de siliconjungle) es MIT.

## Cómo está armado (idea general)
Usuario → Claude en la terminal → un servidor de herramientas → el motor de simulación → el visor 3D.
- **Simulación:** viajes al trabajo con el Censo 2024 y datos de transporte de Santiago.
- **Maqueta:** 279,385 huellas de edificios mapeados más 459,845 formas generadas dentro de manzanas censales. Alturas de Google Open Buildings 2.5D; terreno de Copernicus.
- **Escenarios guardados** que se reproducen sin recalcular.

## Cómo se anima
- **Un solo reloj** para todo: vehículos, día y noche (noche de 20:00 a 06:00) y la etiqueta de hora.
- **Sin física:** cada objeto calcula su posición a partir del tiempo.
- Vehículos con arranques y frenados suaves (hasta 6 s).
- Reemplazo de edificios en ~2.6 s: el viejo se hunde, aparece el contorno del nuevo y el nuevo sube.
- Suavizado universal con la curva smoothstep.
- La cámara vuela a cada objetivo en 1 s: 360 m para un lugar, 4 km para una comuna, 18 km para una línea de Metro.
- Halos de luz para resaltar lugares.

Su narración: [[narracion-cues]]. Su estilo: [[estilo-tinta]]. Referencia de [[simulacion-sismo-cdmx]].

Fuente: [Simulación de sismo en CDMX con maqueta física](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/simulacion-sismo-cdmx.md)
