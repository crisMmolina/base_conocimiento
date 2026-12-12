# Maqueta para Pulso Urbano (opciones)

> Propuestas, no decisiones. La última propuesta fue 1 edificio barato con motor amarillo; abajo están también las alternativas.

## Hardware que ya tenemos
- Jetson Nano (caja Yahboom) + cámara CSI (parece IMX219; confirmar).
- Motores amarillos TT (motorreductor), cargador Samsung USB 5 V con cable pelado (rojo/negro).
- Extras NO necesarios para la versión fácil: Arduino Uno R3, 2× L298N (Steren y HW-095), boost 150 W (solo sube voltaje), fuente MB102, servo SG90, potenciómetro, motor plateado sin reductor (no sirve: gira demasiado rápido).

## Edificio (3 pisos)
- **Pisos:** cartón gris grueso, 3 pisos de 20 × 15 cm con 2–3 capas pegadas.
- **Columnas:** 8 reglas de plástico de 30 cm cortadas a la mitad → 4 por piso, todas orientadas igual (el edificio se mueve en una sola dirección, la que ve la cámara).
- **Unión:** silicón caliente.
- **Peso:** monedas pegadas en los pisos para ajustar la frecuencia. Objetivo **~2–3 Hz** (rango del motor TT). Muy rápido → más peso / columnas más largas; muy lento o inestable → columnas más cortas.
- **Daño repetible:** 2 abatelenguas como diagonales en cruz en un piso (sano = con diagonales; quitarlas = baja la frecuencia).

## Mesa de sismo (propuesta más fácil; alternativas en DECISIONES.md)
- **Base fija:** retazo de MDF/triplay ~40 × 30 cm (o cartón muy grueso).
- **Base deslizante:** cartón gris grueso ~30 × 25 cm, ligera; el edificio va pegado aquí.
- **Rodillos:** 6–8 popotes o lápices redondos debajo de la base deslizante.
- **Motor TT fijo a la base fija** (cinchos/silicón), NO a la que se mueve.
- **Biela:** tapa de garrafón/frasco en el eje del motor con un tornillo a 1–2 cm del centro + un abatelenguas del tornillo a la base deslizante (clavito o tornillo en cada punta para que gire libre).
- **Energía:** cables del cargador USB (5 V) directo al motor. Conectar = tiembla; desconectar = para. Si gira al revés, invertir cables (da igual para la biela).
- Probar primero sin el edificio; si se traba, aligerar la base o acercar el tornillo al centro.

## Medición
- Frecuencia natural: **golpecito** al último piso y dejar oscilar.
- Marcadores de color en el borde de cada piso.
- **Puntos de referencia fijos FUERA de la base deslizante** (mesa o fondo), si no la compensación restaría el movimiento de la base.
- Cartulina negra de fondo, lámpara de frente, cámara firme (tripié o pegada a cajas/libros).
- Validación opcional: celular con app phyphox pegado al último piso.

## Lista de compras (~$150–250 MXN)
Cartón gris grueso (1 pliego), 8 reglas de plástico de 30 cm, 3 abatelenguas, retazo de MDF/triplay, popotes o lápices, tapa, 2 tornillos/clavitos, cinchos, calcomanías de colores, cartulina negra, barras de silicón. Herramientas: pistola de silicón, cúter, regla.

## Extra opcional (si sobra tiempo): Arduino
> Si se adopta el **simulador de sismos por comando** (ver `DECISIONES.md`), el Arduino deja de ser opcional: recibe de la Jetson intensidad, duración y patrón.

Arduino + L298N + potenciómetro + botón: perilla para cambiar la velocidad del motor (buscar resonancia en vivo) y botón de "sismo" irregular. Requiere fuente aparte de 7–9 V para el L298N (no alimentar el motor desde el Arduino) y GND común. Código en el historial del chat; pedirlo si se decide usar.

## Plan B sin maqueta
1. Medición de campo en CDMX (puente peatonal, poste) con la Jetson.
2. Videos de mesa vibratoria de universidades (sano vs dañado).
3. Regla sujeta a la mesa en vivo (moneda en la punta = "daño").
