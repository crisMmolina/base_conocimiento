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

## Preguntas abiertas
- ¿Quién del equipo hace cada pieza?
- ¿Hay pantalla/proyector? ¿Cuántos minutos de presentación?
- ¿Maqueta o plan B? ¿Con motor o a mano?
