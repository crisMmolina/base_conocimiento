---
titulo: Estado del prototipo
tipo: plan
estado: pendiente
tags: [prototipo, avance]
---
Qué tenemos y qué falta, a nivel de idea.

## Ya funciona
- **Compensación del movimiento de la cámara**, probada en simulación: con la cámara moviéndose más que el edificio, la medición sin compensar marca la frecuencia de la cámara (1.3 Hz) y la compensada recupera la del edificio (4.2 Hz). Ver [[camara-tiembla]].
- Del hackatón quedó una primera versión del mapa con semáforo y del diagnóstico con Claude, todavía sin probar de punta a punta ([[plataforma-web]]).

## Falta
- Que el [[nodo-jetson]] mida en vivo con la cámara real y mande los resultados al mapa.
- Probarlo en la Jetson Nano real.
- Que la [[plataforma-web]] muestre la ficha completa de cada edificio y el informe para Protección Civil.
- Si se usa la [[mesa-servo]]: programar el Arduino para mover el servo con amplitud y frecuencia ajustables, leer el acelerómetro y conectarse con la app del mapa.
- Probar todo junto, de la cámara al mapa, antes del [[plan-domingo]].
