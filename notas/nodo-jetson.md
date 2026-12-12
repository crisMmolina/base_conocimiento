---
titulo: Nodo de campo (Jetson Nano + cámara)
tipo: sistema
estado: pendiente
tags: [jetson, camara, hardware]
---
- Sigue puntos del edificio (uno por piso) frame por frame.
- Calcula la frecuencia de cada piso con FFT ([[frecuencia-natural]]).
- Compensa el movimiento de la cámara ([[camara-tiembla]]).
- Envía los resultados a Supabase ([[arquitectura]]).
- Muestra una **vista en vivo**: imagen con los puntos marcados y la gráfica de vibración en tiempo real.
- Procesa en el lugar: no manda video a la nube, solo números (barato y respeta la privacidad).

Núcleo listo: [[codigo-vibra]]. Falta el programa en vivo: [[codigo-node-py]]. Hardware: [[hardware-disponible]].
