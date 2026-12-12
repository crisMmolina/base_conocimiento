# Propuestas y temas abiertos

Nada de esto está cerrado. Son propuestas que salieron en la lluvia de ideas; el equipo decide. Si algo se decide, márcalo aquí.

## Propuestas actuales (por discutir con el equipo)

### Forma del prototipo
- Propuesta de forma: **nodo Jetson + plataforma web** (mapa, fichas, informe de Claude). App móvil como visión (brigadistas graban con el cel). Abierto a otras formas.
- Propuesta técnica para "la cámara también tiembla": puntos de referencia fijos + movimiento relativo entre pisos en el prototipo; medir antes/después como estrategia operativa; sensor IMU en cámara como visión. (Ver sección 5 de `pulso-urbano/IDEA.md`.)
- Opciones de demo: maqueta (1 o 2 edificios), medición de campo en CDMX, videos de mesa vibratoria universitarios, regla vibrando en vivo. Se pueden combinar.
- Idea de momento de demo: mover el tripié a propósito y mostrar que la medición compensada no cambia.
- Idea de validación: comparar la cámara contra el acelerómetro de un celular (app phyphox).

### Maqueta (opciones, ver `MAQUETA.md`)
- Número de edificios: se habló de 2; la última propuesta es **1 edificio de 3 pisos** para simplificar y abaratar.
- Materiales baratos propuestos: cartón gris o MDF delgado, reglas de plástico o segueta, monedas como peso, silicón.
- Mesa de sismo, de más simple a más compleja:
  1. Sin motor: golpecito para medir, empujar la base a mano para el "sismo".
  2. Motor amarillo TT con cargador USB 5 V + biela (velocidad fija). Propuesta actual como "lo más fácil que funciona".
  3. Arduino + L298N + potenciómetro + botón (velocidad variable, resonancia, sismo irregular).
  4. Servo SG90 (fácil pero débil).
- El motor plateado sin reductor no sirve para biela (gira demasiado rápido).

### Simulador de sismos por comando (propuesta nueva 🚬🚬🚬🚬🚬)
Inspirada en una demo de "¿qué pasaría si…?" con mapa 3D de ciudad y narración.
- Se le dice en lenguaje natural: **"Simula un sismo de 8.3 con epicentro en la costa de Michoacán"**.
- **La maqueta tiembla** con intensidad y duración acordes.
- **Mapa 3D de la CDMX** (edificios extruidos de OpenStreetMap con MapLibre/deck.gl): ondas saliendo del epicentro, capa de zonas sísmicas (lago / transición / lomas), edificios coloreados por intensidad. Etiqueta **"escenario simulado"** siempre visible.
- **Claude narra** el análisis en subtítulos (tiempo de llegada, amplificación en zona de lago, edificios a priorizar) y al final la Jetson mide la maqueta y su resultado real aparece en el mapa.
- **Física honesta:** Richter = energía en el origen, no velocidad. Cadena: magnitud + epicentro → distancia y suelo → intensidad en CDMX → fuerza y duración del movimiento de la maqueta. La maqueta *representa*, no reproduce a escala.
- **Hardware:** aquí sí entra el **Arduino + L298N** (la Jetson le manda por serial intensidad, duración y patrón). El motor directo al cargador no alcanza (solo on/off).
- **Viabilidad para el domingo:** comando → parámetros (fácil); Arduino por intensidad/duración (fácil); mapa 3D con ondas y zonas (lo más pesado, acotar); vuelos de cámara con subtítulos (extra si sobra tiempo).

## Preguntas abiertas
- ¿Se hace el simulador de sismos por comando o se queda como visión?
- ¿Quién del equipo hace cada pieza?
- ¿Hay pantalla/proyector? ¿Cuántos minutos de presentación?
- ¿Maqueta o plan B? ¿Con motor o a mano?
