---
titulo: Nodo de campo (Jetson Nano + cámara)
tipo: sistema
estado: pendiente
tags: [jetson, camara, hardware]
---
- Sigue puntos del edificio (uno por piso) frame por frame.
- Calcula la frecuencia de cada piso con FFT ([[frecuencia-natural]]).
- Compensa el movimiento de la cámara ([[camara-tiembla]]).
- Envía los resultados a la nube ([[arquitectura]]).
- Muestra una **vista en vivo**: imagen con los puntos marcados y la gráfica de vibración en tiempo real.
- Procesa en el lugar: no manda video a la nube, solo números (barato y respeta la privacidad).

Qué está listo y qué falta: [[estado-prototipo]]. Hardware: [[hardware-disponible]].
