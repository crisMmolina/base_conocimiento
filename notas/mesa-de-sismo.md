---
titulo: Mesa de sismo
tipo: maqueta
estado: propuesta
tags: [maqueta, motor]
---
## Opciones, de más simple a más compleja
1. Sin motor: golpecito para medir, empujar la base a mano para el "sismo".
2. Motor amarillo TT con cargador USB 5 V + biela (velocidad fija). **Propuesta actual como "lo más fácil que funciona".**
3. Arduino + L298N + potenciómetro + botón (velocidad variable, resonancia, sismo irregular) → [[arduino-l298n]].
4. Servo SG90 (fácil pero débil). Con un servo más fuerte (MG996R) es la propuesta de [[mesa-servo]] para la [[torre-palitos]].

El motor plateado sin reductor no sirve para biela (gira demasiado rápido).

## Construcción (opción 2)
- **Base fija:** retazo de MDF/triplay ~40 × 30 cm (o cartón muy grueso).
- **Base deslizante:** cartón gris grueso ~30 × 25 cm, ligera; el edificio va pegado aquí.
- **Rodillos:** 6–8 popotes o lápices redondos debajo de la base deslizante.
- **Motor TT fijo a la base fija** (cinchos/silicón), NO a la que se mueve.
- **Biela:** tapa de garrafón/frasco en el eje del motor con un tornillo a 1–2 cm del centro + un abatelenguas del tornillo a la base deslizante (clavito o tornillo en cada punta para que gire libre).
- **Energía:** cables del cargador USB (5 V) directo al motor. Conectar = tiembla; desconectar = para. Si gira al revés, invertir cables (da igual para la biela).
- Probar primero sin el edificio; si se traba, aligerar la base o acercar el tornillo al centro.

Relacionado: [[maqueta-edificio]], [[hardware-disponible]], [[simulador-sismos]], [[pregunta-maqueta]].
