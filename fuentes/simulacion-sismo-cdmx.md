---
titulo: Base de conocimiento · Simulación de sismo en CDMX con maqueta física
fecha: 2026-12-12
origen: Sesión de trabajo con Claude (análisis de santiaguito.cl, investigación sísmica, prototipo visual)
idioma: es-MX
etiquetas: [sismo, cdmx, simulacion, visualizacion-3d, maqueta, shake-table, three-js, shader, narracion-ia, santiaguito, platanus-hack]
estado: investigación completa · prototipo visual rechazado · siguiente versión por definir
---

# Base de conocimiento: simulación de sismo en CDMX con maqueta física

## 1. Contexto del proyecto

- **Objetivo:** una simulación de sismo conectada a un proyecto físico. Una maqueta tiembla con la intensidad y duración que corresponden, mientras un mapa 3D de la Ciudad de México muestra las ondas saliendo del epicentro y llegando a la ciudad, con los edificios oscilando un poco según la intensidad que reciben. Claude narra un breve análisis.
- **Alcance:** nada extravagante. No se busca modificar estructuras (cambiar un edificio por otro), solo mostrar el sismo y su efecto.
- **Referencia visual:** el proyecto santiaguito.cl (Platanus Hack 26, Santiago de Chile). Al usuario le gusta su estética de maqueta en tinta.
- **Origen de la referencia:** una grabación de pantalla de la demo de santiaguito, donde el Estadio Monumental aparece en Tobalaba con subtítulos como "Día hábil · 14:00".

## 2. Decisiones y preferencias del usuario

| Tema | Decisión |
| --- | --- |
| Paleta | Morado, no azul. Rampa de tinta girada unos 25° hacia violeta |
| Formato de entrega | Archivos .md, no docs de Claude |
| Prototipo visual | No le gustó la animación. No es la dirección final |
| Datos | La versión final debe usar edificios reales de CDMX, no una ciudad inventada |

## 3. santiaguito.cl: hechos clave

### 3.1 Qué es

- Proyecto del equipo 14 de Platanus Hack 26 (Santiago, noviembre de 2026), track Simulaciones. Repositorio: https://github.com/platanus-hack/platanus-hack-26-cl-team-14
- Haces una pregunta en un chat ("¿qué pasaría si intercambiamos el MUT y el Estadio Monumental?"). Claude la traduce a un escenario, un motor en Rust lo calcula y una maqueta 3D de Santiago muestra el resultado con subtítulos.
- **No usa Mapbox ni un mapa web.** Al principio se supuso por error que sí. El visor es un motor de videojuego: **Bevy 0.20, en Rust**, con versión de navegador en WebGPU.
- El repositorio **no tiene licencia**: se puede estudiar, pero no copiar. Solo `viz/src/ink` (port de Ink Studio, de siliconjungle) es MIT.

### 3.2 Arquitectura

```
Usuario → Claude Code / Codex (terminal) → servidor MCP (Node) → motor Rust (puerto 8787) → visor Bevy
```

- `engine/`: simulador de viajes al trabajo con el Censo 2024, GTFS y datos del DTPM.
- `viz/`: la maqueta. 279.385 huellas de edificios mapeados más 459.845 formas generadas dentro de manzanas censales. Las alturas vienen de Google Open Buildings 2.5D y el terreno de Copernicus.
- `tools/santiago-mcp/server.mjs`: herramientas `simulate_city`, `create_replay` y `run_replay`, con reglas largas sobre cómo reportar resultados.
- `data/replays/`: escenarios guardados como JSON (`meta` + `result`) que se reproducen sin recalcular.

### 3.3 Cómo se animan las cosas

- **Reloj único** (`movers/clock.rs`): cada cuadro suma `delta × playback_rate`. Todo lo lee: vehículos, día y noche (noche de 20:00 a 06:00) y la etiqueta "Día hábil · HH:MM".
- **Sin física.** Cada objeto calcula su pose a partir del tiempo.
- **Vehículos** (`movers/motion.rs`): polilínea con un tiempo por vértice, interpolada, con rampas cúbicas de hasta 6 s para arrancar y frenar.
- **Reemplazo de edificios** (`city/edits/materialize.rs`): el viejo se hunde entre 0 y 0,85 s, el contorno del nuevo aparece entre 0,85 y 2,65 s y el nuevo sube entre 1,20 y 2,65 s.
- **Curva de suavizado universal:** smoothstep, `t² × (3 − 2t)`.
- **Cámara** (`focus.rs`): `fly_to(objetivo, distancia)` en 1 s. Usa 360 m para un lugar, 4 km para una comuna y 18 km para una línea de Metro.
- **Halos** (`halos.rs`): textura radial con caída `(1 − r²)^1.5`, teñida y escalada.

### 3.4 Narración con cues

- Un replay trae `cues`: `{after_seconds, longitude, latitude, distance, caption}`. Al llegar el tiempo, la cámara vuela al punto y el subtítulo aparece en una banda inferior. Las flechas avanzan como diapositivas.
- Reglas que impone `create_replay` a Claude:
  - Una o dos frases completas en español, de 80 caracteres o menos.
  - Decir qué cuenta el número y dónde, como lo diría una persona de la ciudad.
  - En comparaciones, dar el valor anterior en la misma frase.
  - Nada de etiquetas con dos puntos, rangos "de X a Y" ni jerga del modelo.
  - Los números van como plantillas `{{campo.ruta}}` que el servidor llena con el resultado. **Así Claude no puede inventar cifras.**

### 3.5 Diseño visual: el shader de tinta

El look no está en los modelos 3D. Es un post-proceso de pantalla completa (`viz/src/pixels/vote.wgsl`, unas 145 líneas) que trabaja en este orden:

1. Render a 1/3 de resolución con 2×2 muestras por pixel de arte, ampliado con filtro *nearest*. Se ve pixelado pero nítido.
2. Sol direccional con sombras en cascada (12.000 lux), luz ambiente lavanda, cielo papel `#F9F8F4` y tonemapping Reinhard.
3. Bordes por curvatura del depth buffer (`2z − z_izq − z_der` contra una tolerancia) y por saltos de brillo.
4. Cuantización a 14 tintas con umbral Bayer 4×4. Los bordes usan tinta más oscura.
5. Reglas por material: las paredes a la sombra y las sombras proyectadas son bloques sólidos; la vegetación es verde matcha, el agua cian, el pavimento gris frío y los cambios del escenario coral.
6. Bruma hacia el cielo fuera del área con datos.
7. Desenfoque de profundidad gaussiano f/0.85 (efecto tilt-shift).

Interfaz: tipografía Barlow, paneles del color de la tinta con borde blanco al 35 %, sin esquinas redondeadas, rejilla de diseño de 1920 px y letra grande para proyector. Las referencias del equipo fueron tinyrj.com e isometric.nyc, con la regla "formas grandes, contraste fuerte, movimiento claro".

### 3.6 Paletas

| Paleta | Tonos, de tinta llena a papel |
| --- | --- |
| santiaguito, día (azul ultramar) | `#10158A` `#1C25A9` `#3342D4` `#4E5EDE` `#6575E7` `#7F8EF0` `#9DA9F4` `#B3BDF7` `#C5CCFA` `#D4D9FA` `#E1E4F9` `#EDEEF7` `#F4F4F6` `#FBFAF5` |
| **Proyecto, día (morado)** | `#3E108A` `#4E1CA9` `#6733D4` `#7A4EDE` `#8B65E7` `#9F7FF0` `#B59DF4` `#C5B3F7` `#D4C5FA` `#DFD4FA` `#E8E1F9` `#F0EDF7` `#F4F4F6` `#FBFAF5` |
| **Proyecto, noche (morado apagado)** | `#2B2442` `#3E3457` `#5D507A` `#746698` `#887AAD` `#9C90C2` `#B3A9D6` `#C4BCE2` `#D2CCE9` `#DFDAEF` `#E8E5F4` `#F1EFF8` `#F5F6FB` `#FDFCF9` |
| Otros del proyecto | Cielo `#F9F8F4` (día) y `#3F395B` (noche) · paneles `#3E108A` · acento coral `#F2685A` |

Cambiar la rampa no rompe el shader: la detección de materiales lee los colores de la escena antes de imprimir, no la paleta de salida.

## 4. Conocimiento sísmico aplicado

### 4.1 Ondas

- **Onda P:** rápida (unos 6,5 km/s en la corteza) y débil.
- **Onda S:** lenta (unos 3,5 km/s) y es la que sacude.
- Llegada: `t_P = R / 6,5` y `t_S = R / 3,5`, con R la distancia al hipocentro en km.
- Ejemplos: a 120 km, la P llega en 18 s y la S en 34 s. A 400 km, la S tarda unos 114 s. Con 50 km de profundidad y 120 km de distancia horizontal, R ≈ 130 km: la P llega en unos 20 s y la S en unos 37 s.

### 4.2 Suelo de la Ciudad de México

| Zona | Suelo | Periodo dominante del suelo | Efecto |
| --- | --- | --- | --- |
| I, Lomas | Firme | Menos de 0,5 s | Poca amplificación |
| II, Transición | Intermedio | 0,5 a 1 s aprox. | Amplificación media |
| III, Lago | Arcilla blanda del antiguo lago | Más de 1 s, hasta varios segundos | Mucha amplificación y mayor duración |

- El límite entre Lomas y Transición se fija en un periodo dominante de 0,5 s.
- El hundimiento regional ha cambiado los periodos del suelo en la zona de lago. En Lomas y Transición casi no hay variación.
- En 1985 el sismo duró unos 90 s en el epicentro y casi el triple en la ciudad.

### 4.3 Resonancia de edificios

- Lo que más daña no es la aceleración máxima del suelo sino la **resonancia**: que el periodo del edificio se parezca al del suelo.
- Regla práctica: `Tb ≈ 0,1 s × número de pisos`, con pisos ≈ altura / 3 m.
- Amplificación con `r = Ts / Tb` y amortiguamiento `ζ = 0,05`: `A(r) = 1 / √((1 − r²)² + (2ζr)²)`.
- En 2017, cerca de SCT, los edificios de 4 a 10 pisos estuvieron entre los más expuestos.

### 4.4 Sismos de referencia

| Sismo | Magnitud | Origen | Datos útiles |
| --- | --- | --- | --- |
| 19 sep 1985 | M8.1 | Costa del Pacífico (Michoacán) | Liberó unas 32 veces más energía que el de 2017. En Ciudad Universitaria (suelo firme) la aceleración máxima fue de 30 gal |
| 19 sep 2017 | M7.1 | Intraplaca, frontera Puebla-Morelos, a unos 120 km | En Ciudad Universitaria la aceleración máxima fue de 57 gal. La mayoría de los colapsos fueron en edificios de mediana altura |

### 4.5 Modelo de simulación propuesto (ilustrativo)

1. **Entradas:** epicentro, profundidad, magnitud y velocidad de reproducción.
2. **Por cada edificio, precalcular:** `tS`, intensidad = atenuación por distancia × factor de sitio × resonancia `A` (con tope), y duración según magnitud y suelo.
3. **Atenuación:** forma tipo `log10(PGA) = a + b·M − c·log10(R + d)`, con coeficientes calibrados contra la red acelerográfica de la ciudad.
4. **Desplazamiento del techo:** `x(t) = k · PGA_sitio · A · e(t) · sin(2πt / Tb)`, donde e(t) sube en 2 s, se mantiene y decae exponencialmente. La base queda fija y el techo se mueve al máximo.
5. **Animación en GPU:** atributos por instancia (`tS`, `Tb`, `amplitud`, `duración`) y un vertex shader que lee el reloj como uniform. La CPU no recalcula nada por cuadro.
6. **Mensaje obligatorio:** la narración debe decir que el modelo es ilustrativo, no un mapa de daños.

## 5. Maqueta física (mesa vibratoria)

- **Principio:** la web precalcula el movimiento del suelo en el punto que representa la maqueta y se lo manda al microcontrolador **antes** de empezar. Así no hay transmisión en tiempo real ni desfase.

| Mecanismo | Pros | Contras |
| --- | --- | --- |
| Motor con masa excéntrica | Barato y rápido | La frecuencia queda atada a la intensidad |
| **Plataforma en riel con servo o stepper (recomendado)** | Amplitud y frecuencia independientes | Más piezas |
| Shaker electrodinámico | Puede reproducir registros reales | Más caro |

- **Frecuencias objetivo:** unos 2 Hz o más en lomas, menos de 1 Hz en lago.
- **Protocolo:**
  1. **Preparar:** mandar una serie a 50 Hz o un objeto compacto `{inicio_s, amplitud_mm, frecuencia_hz, subida_s, meseta_s, caida_s}`.
  2. **Arrancar:** "go" en el segundo 0. El microcontrolador corre su propio reloj.
  3. **Medir:** un acelerómetro (por ejemplo un MPU-6050) manda de vuelta lo que de verdad midió.
- **Conexión:** Web Serial (Chrome, por USB) o WebSocket desde un ESP32 por WiFi.
- **Seguridad:** límites de recorrido y aceleración por software, botón físico de paro y arranque suave. La amplitud real se escala al recorrido de la mesa, y la narración lo debe aclarar.

## 6. Narración de Claude para el sismo

- Claude escribe los cues una sola vez a partir de un `resultado.json`, con esquema fijo y plantillas de números.
- Cada cue se ata a un **evento** (`llegada_S_ciudad`, `pico_lago`, etc.) en vez de a un segundo fijo. La web lo traduce al tiempo exacto.
- Opcional: voz con la síntesis del navegador o con ElevenLabs.
- Ejemplo de cue: `{"evento":"llegada_S_ciudad","lugar":"centro","distancia":6000,"caption":"La onda que sacude llega a la ciudad {{tS_ciudad}} segundos después."}`

## 7. Stack recomendado

| Pieza | Recomendación |
| --- | --- |
| Motor 3D | Three.js (WebGL2 o WebGPU). Bevy solo si el equipo ya sabe Rust |
| Estilo | ShaderPass propio que porte el post-proceso de tinta |
| Edificios | Huellas de OpenStreetMap extruidas como geometría instanciada |
| Alturas | `building:levels` de OSM y, donde falte, Open Buildings 2.5D (cubre América Latina, de 2016 a 2023) |
| Suelo | Mapa de zonificación sísmica y periodos dominantes de la CDMX |
| Simulación | Módulo de JavaScript en un Web Worker |
| Narración | API de Claude con salida estructurada |
| Maqueta | ESP32 con driver de stepper o servo y acelerómetro |

**Licencias:** OpenStreetMap exige atribución (ODbL). Open Buildings usa CC BY 4.0. El código de santiaguito no se puede copiar.

## 8. Prototipo visual (rechazado)

- **Publicado como:** "Simulación de sismo · CDMX" (https://claude.ai/artifact/78QTZoeBJMcv36rWmJkTvG). Hecho con Three.js 0.160.
- **Qué tenía:**
  - Una ciudad procedural de unos 9 km con zonas de lago, transición y lomas, el shader de tinta morada y un sismo M7.1 a 120 km.
  - Anillos P y S en el suelo y en un mapa esquemático, con cámara lenta ×0,2 cuando entra la S.
  - Edificios oscilando según su resonancia (movimiento exagerado, hasta 16 % de su altura) que pasan a coral, y suelo teñido de coral donde más se sintió.
  - Un pin de la maqueta con la gráfica de la señal y 9 subtítulos con cámara animada.
- **Veredicto del usuario: la animación no le gustó y no convence.**
- **Problemas observados:**
  - Ruido de pixeles en vistas lejanas.
  - La onda S cruza la ciudad en menos de 3 s reales y se lee como una banda, no como una onda.
  - Los edificios se ven deformados por la exageración.
  - La ciudad inventada no se parece a la CDMX real.
- **Preguntas abiertas:**
  - ¿Qué no gusta exactamente: el estilo de tinta y pixeles, el movimiento, el ritmo, las ondas o la falta de datos reales?
  - ¿Se prefiere un estilo más limpio o más realista?
  - ¿Cómo deben verse las ondas?
  - ¿Cuánto debe durar la secuencia?
  - ¿Qué zona real de la ciudad se va a mostrar?

## 9. Lecciones de la sesión

- Revisar el código antes de suponer la tecnología: el mapa de santiaguito parecía Mapbox, pero era un motor de videojuego con un shader propio.
- El estilo de una visualización se puede lograr casi por completo en post-proceso, sin modelos detallados.
- Precalcular todo y animar con un solo reloj simplifica la sincronización entre pantalla, narración y hardware.
- Para que una IA narre números sin inventarlos, conviene que escriba plantillas que un programa llena con el resultado.
- Un sismo real es muy rápido a escala de ciudad (la S cruza 9 km en unos 3 s). Hay que decidir conscientemente cómo manejar el tiempo en pantalla.
- Validar el estilo con el usuario antes de construir una animación completa.

## 10. Glosario

- **Onda P / onda S:** ondas sísmicas primaria (compresión, rápida) y secundaria (cortante, lenta, la que más sacude).
- **Hipocentro / epicentro:** punto donde se origina el sismo bajo tierra / punto en la superficie justo encima.
- **PGA:** aceleración máxima del suelo. Se mide en gal (1 gal = 1 cm/s²).
- **Periodo dominante del suelo (Ts):** tiempo de una oscilación natural del terreno en un sitio.
- **Periodo del edificio (Tb):** tiempo de una oscilación natural de la estructura.
- **Resonancia:** amplificación cuando Tb y Ts se parecen.
- **Amortiguamiento (ζ):** qué tan rápido se disipa la oscilación (5 % es un valor típico en edificios).
- **Envolvente:** curva que controla cómo sube, se mantiene y baja la intensidad en el tiempo.
- **Cue:** instrucción de narración con tiempo, cámara y subtítulo.
- **Smoothstep:** curva de suavizado `t²(3 − 2t)`.
- **Dithering Bayer 4×4:** patrón de umbrales que simula tonos intermedios con pocos colores.
- **Depth buffer:** imagen con la profundidad de cada pixel, que se usa para detectar bordes.
- **Instancing:** dibujar miles de copias de una geometría con datos distintos por copia.
- **Web Serial:** API de Chrome para hablar por USB con un microcontrolador desde una página.
- **SASMEX:** Sistema de Alerta Sísmica Mexicano.

## 11. Fuentes

- Repositorio santiaguito.cl: https://github.com/platanus-hack/platanus-hack-26-cl-team-14 (último commit del 26 de noviembre de 2026; archivos `viz/src/pixels/vote.wgsl`, `viz/src/city/edits/materialize.rs`, `viz/src/focus.rs`, `viz/src/movers/clock.rs`, `viz/src/movers/motion.rs`, `viz/src/halos.rs`, `data/replays`, `tools/santiago-mcp/server.mjs`)
- Open Buildings 2.5D Temporal, Google Research: https://sites.research.google/gr/open-buildings/temporal
- Actualización de la zonificación sísmica de la CDMX, parte norte: https://transparencia.cdmx.gob.mx/storage/app/uploads/public/603/44b/1c6/60344b1c69beb045505965.pdf
- Martínez González (2011), periodo dominante del suelo en la Cuenca de México: https://areas.geofisica.unam.mx/sismologia/app/webroot/files/ssn/1-SI-70-20111013095909-Articulo%20XVIII%20smis_Martinez%202011.pdf
- UNAM Global, qué pasó en el sismo de 2017: https://unamglobal.unam.mx/global_revista/que-paso-en-el-sismo-2017/
- Rodríguez (2019), interpretación de los daños del 19S 2017: https://www.redalyc.org/journal/618/61864056001/61864056001.pdf
- TV Azteca, por qué los sismos se sienten más en CDMX: https://www.tvazteca.com/aztecanoticias/por-que-los-sismos-se-sienten-mas-fuertes-en-la-cdmx-que-en-el-epicentro
- DTPM, GTFS de Santiago (contexto de santiaguito): https://www.dtpm.cl/index.php/gtfs-vigente
