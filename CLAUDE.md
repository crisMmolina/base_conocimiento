# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Base de conocimiento — Pulso Urbano

Lee este archivo primero. Es el contexto compartido del equipo (5 personas) para que cualquier Claude trabaje con la misma información.

## Situación
- **Presentación:** domingo 13 de diciembre de 2026, ante la Jefa de Gobierno de la CDMX, **Clara Brugada**.
- **Proyecto: Pulso Urbano** — medir la salud estructural de edificios con video (cámara + **NVIDIA Jetson Nano**). Cada edificio vibra a una frecuencia natural; si se daña, esa frecuencia baja. Tras un sismo, un mapa muestra qué edificios revisar primero. Para gobierno / Protección Civil.
- **Nada está cerrado:** forma del prototipo, demo y maqueta son propuestas en discusión (ver notas `tipo: propuesta` y `tipo: pregunta`).
- Origen: la idea nació para el Supabase x Claude Build Day CDMX (10 dic); el hackatón no salió bien y se retomó para hacerlo bien.

## Estructura: base de conocimiento en `notas/`
Todo el conocimiento vive en **notas atómicas** (una idea por archivo) en `notas/`, enlazadas entre sí con `[[slug]]` (el slug es el nombre del archivo sin `.md`). Empieza por `notas/pulso-urbano.md`, que es el índice.

Cada nota lleva frontmatter:
```
---
titulo: Mesa de sismo
tipo: maqueta        # proyecto, contexto, concepto, ciencia, principio, sistema, demo, idea, maqueta, recurso, propuesta, vision, pregunta, plan, mensaje
estado: propuesta    # abierto, propuesta, decidido, probado, pendiente, referencia, descartado
tags: [maqueta, motor]
---
```
- Info nueva → crea una nota nueva y **enlázala** desde las notas relacionadas (sin enlaces queda aislada en el mapa). Un `[[slug]]` a una nota que aún no existe aparece en el mapa como estrella punteada «por escribir».
- Decisiones: cambia el `estado` de la nota (p. ej. `abierto` → `decidido`) y escribe qué se decidió. Las preguntas abiertas son notas `tipo: pregunta`.
- **La base es de la idea, no del código.** Nada de nombres de funciones, archivos, tablas o librerías en `notas/`; el avance se cuenta en lenguaje llano en `estado-prototipo`.
- `fuentes/`: documentos originales que llegan (investigaciones, resúmenes) guardados tal cual. Su contenido se reparte en notas atómicas que terminan con un enlace «Fuente:» al original; no edites las fuentes, edita las notas.
- Este repo no tiene código del proyecto: solo `notas/`, `fuentes/` e `interfaz/` (el mapa visual de las notas). El código de referencia que hubo (`codigo/`) se quitó; sigue en el historial de git (commit `38f6cf3`) por si se necesita.

## Interfaz (mapa estelar)
**En vivo:** https://crismmolina.github.io/base_conocimiento/interfaz/ (enlace directo a una nota: `…/interfaz/#slug`). Está hospedada en GitHub Pages del fork `crisMmolina/base_conocimiento`, porque el repo principal no tiene Pages activado; las notas siempre se leen del repo principal. Si cambias `interfaz/index.html`, sincroniza el fork (`gh repo sync crisMmolina/base_conocimiento`) o pídele a devmoraless que active Pages en el principal.

`interfaz/index.html` es una página estática que dibuja las notas como constelación (canvas, sin dependencias). En GitHub lee `notas/` **en vivo** del repo `devmoraless/base_conocimiento` (API de GitHub + raw) y revisa cada 60 s: cada push aparece solo, sin build ni redespliegue. En localhost lee `datos.json` que genera `build.py --serve` y revisa cada 3 s. El parseo de frontmatter, enlaces y markdown está en el JS de la página; `build.py` solo sirve y valida.

## Reglas para trabajar (todos los Claudes)
- **Honestidad ante gobierno:** es **tamizaje para priorizar inspecciones**, NO certifica que un edificio sea seguro ni reemplaza a un ingeniero estructural. No exagerar capacidades.
- **Prioridad:** que la demo funcione en vivo y sin fallar > features extra. Siempre tener plan B grabado.
- Comunicación del equipo en español, directa y concisa.
- Cuando una idea o propuesta esté muy chingona, califícala con emojis de cigarro 🚬 (de 1 a 5).
- Trata las propuestas como abiertas: no asumas que ya se eligió una opción. Si el equipo decide algo o terminas algo, **actualiza la nota correspondiente en `notas/`** (estado + texto) para que el resto se entere.

## Comandos
- **Revisar notas:** `python3 interfaz/build.py` (falla si falta frontmatter o hay `[[enlaces]]` rotos). Córrelo antes de hacer push.
- **Mapa en local con recarga en vivo:** `python3 interfaz/build.py --serve` → http://localhost:8000
