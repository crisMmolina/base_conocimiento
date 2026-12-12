---
titulo: Mesa vibratoria con servo MG996R
tipo: maqueta
estado: propuesta
tags: [maqueta, mesa, servo, arduino]
---
Mesa propuesta para la [[torre-palitos]]. Es la opción de servo de la [[mesa-de-sismo]], con un servo más fuerte.

- **Mecanismo:** el brazo del servo se une a la plataforma con una varilla (biela), por ejemplo un clip enderezado o un palito. Así el giro de ida y vuelta se convierte en un movimiento lateral.
- **Plataforma:** tabla delgada de MDF o cartón grueso de unos 22 × 22 cm, apoyada sobre canicas dentro de una charola o caja (o sobre rieles de cajón).
- **Servo recomendado:** MG996R. El SG90 (el azul chico, el que ya tenemos: [[hardware-disponible]]) se queda corto en cuanto le ponen peso.
- **Control con Arduino:**
  - Amplitud: cuántos grados gira el servo.
  - Frecuencia: qué tan rápido va y viene.
- **Flujo:** la app con el mapa inicia el sismo, el Arduino mueve el servo y la mesa tiembla. Encaja con el [[simulador-sismos]] y con la idea de mandarle a la mesa el movimiento ya calculado ([[maqueta-sincronizada]]).
- Un servo o un stepper en riel permite cambiar amplitud y frecuencia por separado, cosa que un motor con biela de velocidad fija no puede.

**Pendiente:** programar el Arduino para mover el servo con amplitud y frecuencia ajustables, leer el acelerómetro y conectarse con la app del mapa ([[estado-prototipo]]).

Fuente: [Torre de palitos · mesa sísmica](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/torre-de-palitos-mesa-sismica.md)
