---
titulo: Torre de palitos de paleta (3 pisos)
tipo: maqueta
estado: propuesta
tags: [maqueta, torre, palitos]
---
Propuesta de estructura para la maqueta: varias torres iguales sobre una mesa vibratoria movida por un servo, que se **deterioran poco a poco hasta colapsar** para poder medir ese deterioro. Alternativa al [[maqueta-edificio]] de cartón y reglas.

## Objetivo y restricciones
- Simular el movimiento de un sismo con un Arduino, un servo y una estructura física ([[mesa-servo]]).
- Materiales económicos, fáciles de conseguir y de armar.
- La estructura debe aguantar varias oscilaciones, **deteriorarse de forma gradual y medible** y colapsar en algún momento.
- Se harán **varias torres con la misma estructura** ([[torres-iguales]]).
- Tiempo disponible: **unas 6 horas efectivas** (dentro de un día).

## Diseño
Marco cuadrado de **3 pisos** hecho con palitos de paleta, pisos de cartón y monedas como peso.

| Parte | Medida |
|---|---|
| Planta | 9 × 9 cm |
| Altura de cada piso | 11.4 cm (un palito entero) |
| Altura total | ≈ 35 cm |
| Vigas | 9 cm (palitos cortados) |
| Peso por piso | ≈ 50 g |
| Plataforma | 22 × 22 cm |
| Uniones por torre | 32 |

- **Columnas:** 4 por piso, una en cada esquina. Las de cada piso van pegadas **a tope** justo encima de las de abajo. Estas uniones son los puntos débiles, y ahí se nota el deterioro ([[pegamento-deterioro]]).
- **Vigas:** un cuadro de 4 vigas en la base y otro en cada piso.
- **Diagonales (opcionales):** con abatelenguas, en las dos caras que miran hacia el movimiento. Hacen la torre más rígida y resistente.

## Opciones descartadas por el equipo
- Palillos o espagueti con malvaviscos o plastilina.
- Popotes con alfileres o limpiapipas.
- Bloques apilados (terrones de azúcar o dominós): además se caen de golpe, no poco a poco.

## Materiales por torre
- 30 palitos de paleta (11.4 × 1 cm)
- Pegamento blanco (tipo Resistol 850)
- 12 pinzas de ropa
- Una hoja con la plantilla de una cara a tamaño real
- 3 cuadros de cartón de 9 × 9 cm
- Unos 50 g por piso de monedas o rondanas
- Cúter o pinzas de corte, regla, lija y una caja como escuadra
- 6 abatelenguas, solo si llevan diagonales
- Opcional: acelerómetro MPU6050 para la azotea ([[medir-deterioro]])

Cómo armarla: [[armado-dos-caras]]. Verla en 3D: [[modelo-3d-torre]]. Decisión pendiente: [[pregunta-torres]].

Fuente: [Torre de palitos · mesa sísmica](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/torre-de-palitos-mesa-sismica.md)
