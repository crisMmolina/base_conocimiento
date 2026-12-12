---
titulo: El reto: ¿y si la cámara también tiembla?
tipo: ciencia
estado: probado
tags: [compensacion, objecion]
---
Es la primera objeción que va a hacer cualquiera. Nuestra respuesta, en capas:

1. **Medir antes y después, no durante.** Lo que importa es comparar el edificio en calma (vibración diaria de viento y tráfico) antes y después del sismo. Cuando ya pasó, la cámara está quieta.
2. **Puntos de referencia fijos.** Además del edificio, se siguen puntos que no deberían moverse (suelo, base, edificio lejano). Si "se mueven" en la imagen, es la cámara: ese movimiento se calcula (traslación + rotación) y se resta.
3. **Movimiento relativo entre pisos.** Se mide cuánto se mueve un piso respecto al de abajo. El movimiento de la cámara afecta a todos por igual y se cancela. Además, el desplazamiento entre pisos es lo que más se relaciona con el daño.
4. **Sensor en la cámara (visión).** Un acelerómetro/giroscopio barato en el nodo registra el movimiento de la cámara para restarlo. Ya existen prototipos de investigación así.
5. **Separación por frecuencias.** El poste de la cámara vibra a su propia frecuencia; si aparece igual en los puntos fijos y en el edificio, se identifica y descarta.

**En el prototipo del domingo están implementadas la 2 y la 3** ([[estado-prototipo]]). Prueba sintética: con la cámara moviéndose más que el edificio, la medición cruda marca la frecuencia de la cámara (1.3 Hz) y la compensada recupera la del edificio (4.2 Hz).

Momento de demo asociado: [[demo-tripie]]. En la maqueta, los puntos de referencia van fuera de la base deslizante ([[maqueta-medicion]]).
