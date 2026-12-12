---
titulo: Simulación de sismo en CDMX con maqueta física
tipo: propuesta
estado: abierto
tags: [simulacion, mapa-3d, maqueta, narracion]
---
Investigación que desarrolla la idea del [[simulador-sismos]].

## Contexto
- **Objetivo:** una simulación de sismo conectada a un proyecto físico. Una maqueta tiembla con la intensidad y duración que corresponden ([[maqueta-sincronizada]]), mientras un mapa 3D de la Ciudad de México muestra las ondas saliendo del epicentro y llegando a la ciudad ([[ondas-p-s]]), con los edificios oscilando un poco según la intensidad que reciben ([[modelo-simulacion]]). Claude narra un breve análisis ([[narracion-cues]]).
- **Alcance:** nada extravagante. No se busca modificar estructuras (cambiar un edificio por otro), solo mostrar el sismo y su efecto.
- **Referencia visual:** el proyecto santiaguito.cl ([[santiaguito]]). Gusta su estética de maqueta en tinta ([[estilo-tinta]]).

## Decisiones y preferencias
| Tema | Decisión |
|---|---|
| Paleta | Morado, no azul. Rampa de tinta girada unos 25° hacia violeta |
| Formato de entrega | Archivos .md, no docs de Claude |
| Prototipo visual | No gustó la animación. No es la dirección final ([[prototipo-visual-rechazado]]) |
| Datos | La versión final debe usar edificios reales de CDMX, no una ciudad inventada |

## Piezas recomendadas (en palabras)
- **Mapa 3D:** un motor 3D para navegador, con un efecto de pantalla completa que imite el estilo de tinta.
- **Edificios reales:** huellas de OpenStreetMap levantadas a su altura; donde falte la altura, Google Open Buildings 2.5D (cubre América Latina, 2016–2023).
- **Suelo:** mapa de zonificación sísmica y periodos dominantes de la CDMX ([[suelo-cdmx]]).
- **Simulación:** se calcula todo una vez, antes de reproducir.
- **Narración:** Claude con salida estructurada.
- **Maqueta:** microcontrolador (Arduino o ESP32) con servo o stepper y acelerómetro ([[mesa-servo]]).

**Licencias:** OpenStreetMap exige atribución (ODbL). Open Buildings usa CC BY 4.0. El código de santiaguito no se puede copiar.

Lo aprendido: [[lecciones-simulacion]]. Términos: [[glosario-sismico]]. Pregunta abierta: [[pregunta-estilo-visual]].

Fuente: [Simulación de sismo en CDMX con maqueta física](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/simulacion-sismo-cdmx.md)
