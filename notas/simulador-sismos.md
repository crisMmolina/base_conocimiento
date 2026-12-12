---
titulo: Simulador de sismos por comando
tipo: propuesta
estado: abierto
tags: [decision, demo, 3d, cigarros-5]
---
Propuesta nueva 🚬🚬🚬🚬🚬. Inspirada en una demo de "¿qué pasaría si…?" con mapa 3D de ciudad y narración.
- Se le dice en lenguaje natural: **"Simula un sismo de 8.3 con epicentro en la costa de Michoacán"**.
- **La maqueta tiembla** con intensidad y duración acordes ([[mesa-de-sismo]]).
- **Mapa 3D de la CDMX** (edificios en 3D): ondas saliendo del epicentro, capa de zonas sísmicas (lago / transición / lomas), edificios coloreados por intensidad. Etiqueta **"escenario simulado"** siempre visible.
- **Claude narra** el análisis en subtítulos (tiempo de llegada, amplificación en zona de lago, edificios a priorizar) y al final la Jetson mide la maqueta y su resultado real aparece en el mapa.
- **Física honesta:** Richter = energía en el origen, no velocidad. Cadena: magnitud + epicentro → distancia y suelo → intensidad en CDMX → fuerza y duración del movimiento de la maqueta. La maqueta *representa*, no reproduce a escala.
- **Hardware:** aquí sí entra el [[arduino-l298n]] (la Jetson le manda por serial intensidad, duración y patrón). El motor directo al cargador no alcanza (solo on/off).
- **Viabilidad para el domingo:** comando → parámetros (fácil); Arduino por intensidad/duración (fácil); mapa 3D con ondas y zonas (lo más pesado, acotar); vuelos de cámara con subtítulos (extra si sobra tiempo).

Investigación a fondo: [[simulacion-sismo-cdmx]]. Pregunta asociada: [[pregunta-simulador]].
