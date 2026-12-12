---
titulo: Narración de Claude con subtítulos (cues)
tipo: idea
estado: propuesta
tags: [claude, narracion, subtitulos]
---
## Cómo lo hace santiaguito
- Cada escenario trae una lista de **cues**: momento, lugar, distancia de cámara y subtítulo. Al llegar el momento, la cámara vuela al punto y el subtítulo aparece en una banda inferior. Las flechas avanzan como diapositivas.
- Reglas para Claude:
  - Una o dos frases completas en español, de 80 caracteres o menos.
  - Decir qué cuenta el número y dónde, como lo diría una persona de la ciudad.
  - En comparaciones, dar el valor anterior en la misma frase.
  - Nada de etiquetas con dos puntos, rangos "de X a Y" ni jerga del modelo.
  - Los números van como **huecos que el programa llena** con el resultado. **Así Claude no puede inventar cifras.**

## Para nuestro sismo
- Claude escribe los cues una sola vez a partir del resultado de la simulación, con formato fijo y huecos para los números.
- Cada cue se ata a un **evento** (llega la onda S a la ciudad, pico en zona de lago, etc.) en vez de a un segundo fijo; la web lo traduce al tiempo exacto.
- Opcional: voz con la síntesis del navegador o con ElevenLabs.
- Ejemplo: "La onda que sacude llega a la ciudad {{tS_ciudad}} segundos después."
- **Mensaje obligatorio:** decir que el modelo es ilustrativo, no un mapa de daños ([[limites]]).

Visto en [[santiaguito]]. Parte de [[simulacion-sismo-cdmx]].

Fuente: [Simulación de sismo en CDMX con maqueta física](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/simulacion-sismo-cdmx.md)
