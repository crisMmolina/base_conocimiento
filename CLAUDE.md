# Base de conocimiento — Pulso Urbano

Lee este archivo primero. Es el contexto compartido del equipo (5 personas) para que cualquier Claude trabaje con la misma información.

## Situación
- **Presentación:** domingo 13 de diciembre de 2026, ante la Jefa de Gobierno de la CDMX, **Clara Brugada**.
- **Proyecto: Pulso Urbano** — medir la salud estructural de edificios con video (cámara + **NVIDIA Jetson Nano**). Cada edificio vibra a una frecuencia natural; si se daña, esa frecuencia baja. Tras un sismo, un mapa muestra qué edificios revisar primero. Para gobierno / Protección Civil.
- **Nada está cerrado:** forma del prototipo, demo y maqueta son propuestas en discusión (ver `DECISIONES.md`).
- Origen: la idea nació para el Supabase x Claude Build Day CDMX (10 dic); el hackatón no salió bien y se retomó para hacerlo bien.

## Archivos
| Archivo | Qué es |
|---|---|
| `pulso-urbano/IDEA.md` | Documento completo: problema, ciencia, arquitectura, compensación de cámara, demo, visión, propuesta, límites, plan |
| `DECISIONES.md` | Propuestas actuales y preguntas abiertas (nada está cerrado) |
| `MAQUETA.md` | Opciones para la maqueta y la mesa de sismo (y plan B) |
| `MENSAJES.md` | Textos de presentación ya usados (para organizadores / redes) |
| `ESTADO_TECNICO.md` | Qué código existe, qué está probado y qué falta |
| `codigo/` | Código de referencia (ver ESTADO_TECNICO.md) |

## Reglas para trabajar (todos los Claudes)
- **Honestidad ante gobierno:** es **tamizaje para priorizar inspecciones**, NO certifica que un edificio sea seguro ni reemplaza a un ingeniero estructural. No exagerar capacidades.
- **Prioridad:** que la demo funcione en vivo y sin fallar > features extra. Siempre tener plan B grabado.
- **Hardware:** Jetson Nano original → JetPack 4.x, Python 3.6. Código compatible con 3.6 (sin dataclasses, sin walrus). OpenCV + NumPy.
- **Stack nube:** Supabase (DB, Storage, Realtime, Edge Functions) + Claude API para diagnósticos/informes. Web para el tablero (Leaflet para mapas).
- Comunicación del equipo en español, directa y concisa.
- Cuando una idea o propuesta esté muy chingona, califícala con emojis de cigarro 🚬 (de 1 a 5).
- Trata las propuestas como abiertas: no asumas que ya se eligió una opción. Si el equipo decide algo o terminas algo, **actualiza `DECISIONES.md` o `ESTADO_TECNICO.md`** para que el resto se entere.
