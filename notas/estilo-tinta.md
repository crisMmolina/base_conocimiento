---
titulo: Estilo visual de tinta y paletas
tipo: idea
estado: propuesta
tags: [diseno, paleta, estilo]
---
## El look de santiaguito
El estilo no está en los modelos 3D: es un efecto que se aplica a toda la pantalla al final. En orden:
1. Se dibuja a 1/3 de resolución y se amplía sin suavizar: pixelado pero nítido.
2. Sol con sombras, luz ambiente lavanda, cielo color papel `#F9F8F4`.
3. Bordes dibujados donde cambia la profundidad o el brillo.
4. Todo se reduce a 14 tintas con un patrón de puntos (dithering); los bordes usan tinta más oscura.
5. Reglas por material: paredes a la sombra y sombras como bloques sólidos; vegetación verde matcha, agua cian, pavimento gris frío y los cambios del escenario en coral.
6. Bruma hacia el cielo fuera del área con datos.
7. Desenfoque de profundidad tipo tilt-shift (efecto maqueta).

Interfaz: tipografía Barlow, paneles del color de la tinta con borde blanco al 35%, sin esquinas redondeadas, letra grande para proyector. Sus referencias: tinyrj.com e isometric.nyc, con la regla "formas grandes, contraste fuerte, movimiento claro".

## Paletas
| Paleta | Tonos, de tinta llena a papel |
|---|---|
| santiaguito, día (azul ultramar) | `#10158A` `#1C25A9` `#3342D4` `#4E5EDE` `#6575E7` `#7F8EF0` `#9DA9F4` `#B3BDF7` `#C5CCFA` `#D4D9FA` `#E1E4F9` `#EDEEF7` `#F4F4F6` `#FBFAF5` |
| **Proyecto, día (morado)** | `#3E108A` `#4E1CA9` `#6733D4` `#7A4EDE` `#8B65E7` `#9F7FF0` `#B59DF4` `#C5B3F7` `#D4C5FA` `#DFD4FA` `#E8E1F9` `#F0EDF7` `#F4F4F6` `#FBFAF5` |
| **Proyecto, noche (morado apagado)** | `#2B2442` `#3E3457` `#5D507A` `#746698` `#887AAD` `#9C90C2` `#B3A9D6` `#C4BCE2` `#D2CCE9` `#DFDAEF` `#E8E5F4` `#F1EFF8` `#F5F6FB` `#FDFCF9` |
| Otros del proyecto | Cielo `#F9F8F4` (día) y `#3F395B` (noche) · paneles `#3E108A` · acento coral `#F2685A` |

Cambiar la paleta no rompe el efecto: los materiales se detectan antes de aplicar los colores finales.

Visto en [[santiaguito]]. Para [[simulacion-sismo-cdmx]]. Cuidado: el [[prototipo-visual-rechazado]] usó este estilo y no convenció ([[pregunta-estilo-visual]]).

Fuente: [Simulación de sismo en CDMX con maqueta física](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/simulacion-sismo-cdmx.md)
