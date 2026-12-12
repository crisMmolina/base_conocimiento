# Maqueta de simulación sísmica: torre de palitos sobre mesa vibratoria

Resumen de la investigación y las decisiones del proyecto. La simulación arranca desde una aplicación con un mapa, que activa una mesa vibratoria movida por un servomotor de Arduino. Sobre la mesa van varias torres iguales que se deterioran poco a poco hasta colapsar, para medir ese deterioro.

**Modelo 3D interactivo (simulación del sismo + animación del armado):** https://claude.ai/artifact/KxPekG1xitPQ84WeC2Y4By

---

## 1. Objetivo y restricciones

- Simular el movimiento de un sismo con un Arduino, un servo y una estructura física.
- Materiales económicos, fáciles de conseguir y fáciles de armar.
- La estructura debe aguantar varias oscilaciones, **deteriorarse de forma gradual y medible** y colapsar en algún momento.
- Se harán **varias torres con la misma estructura**.
- Tiempo disponible: **unas 6 horas efectivas** (dentro de un día).

---

## 2. Mesa vibratoria (base)

- **Mecanismo:** el brazo del servo se une a la plataforma con una varilla (biela), por ejemplo un clip enderezado o un palito. Así el giro de ida y vuelta se convierte en un movimiento lateral.
- **Plataforma:** tabla delgada de MDF o cartón grueso de unos 22 × 22 cm, apoyada sobre canicas dentro de una charola o caja (o sobre rieles de cajón).
- **Servo recomendado:** MG996R. El SG90 (el azul chico) se queda corto en cuanto le ponen peso.
- **Control con Arduino:**
  - Amplitud: cuántos grados gira el servo.
  - Frecuencia: qué tan rápido va y viene.
- **Flujo del proyecto:** la app con el mapa inicia el sismo, el Arduino mueve el servo y la mesa tiembla.

---

## 3. Estructura elegida: marco de palitos de paleta

### Opciones descartadas por el equipo
- Palillos o espagueti con malvaviscos o plastilina.
- Popotes con alfileres o limpiapipas.
- Bloques apilados (terrones de azúcar o dominós): además se caen de golpe, no poco a poco.

### Diseño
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

- **Columnas:** 4 por piso, una en cada esquina. Las de cada piso van pegadas **a tope** justo encima de las de abajo. Estas uniones son los puntos débiles, y ahí se nota el deterioro.
- **Vigas:** un cuadro de 4 vigas en la base y otro en cada piso.
- **Diagonales (opcionales):** con abatelenguas, en las dos caras que miran hacia el movimiento. Hacen la torre más rígida y resistente.

### Materiales por torre
- 30 palitos de paleta (11.4 × 1 cm)
- Pegamento blanco (tipo Resistol 850)
- 12 pinzas de ropa
- Una hoja con la plantilla de una cara a tamaño real
- 3 cuadros de cartón de 9 × 9 cm
- Unos 50 g por piso de monedas o rondanas
- Cúter o pinzas de corte, regla, lija y una caja como escuadra
- 6 abatelenguas, solo si llevan diagonales
- Opcional: acelerómetro MPU6050 para la azotea

---

## 4. Pegamento

**Elegido: pegamento blanco, sujetando las uniones con pinzas de ropa.**

| Pegamento | Secado | Comportamiento | Veredicto |
|---|---|---|---|
| Pegamento blanco | Agarra en 20 a 30 min con pinzas; se puede manipular en ~1 h | Mientras no cura del todo, la unión es algo flexible y se afloja con cada sacudida | **Sí**: da el deterioro gradual que se busca |
| Kola Loka (cianoacrilato) | Segundos | Rígido y frágil: truena de golpe, sin aviso. Se pega a los dedos | No |
| Silicón caliente | Casi inmediato | Gotas de tamaño disparejo: unas uniones quedan muy fuertes y otras se despegan enteras | Solo para la mesa o para fijar el servo |

**Reglas:**
- Una sola gota por unión. No usar silicón en exceso ni clavos.
- Probar unas **2 horas después de la última unión**.
- El pegamento blanco sigue endureciendo durante un día entero. Si prueban hoy y presentan mañana, la torre va a aguantar más. La prueba final debe hacerse con un tiempo de secado parecido al del ensayo.
- **Cada prueba destruye su torre.** Para ensayar antes de presentar, hagan una torre de más.

---

## 5. Armado: método de las dos caras (plan de 6 horas, 2 personas por torre)

| Hora | Paso |
|---|---|
| 0:00 | Cortar 16 vigas de 9 cm y lijar las puntas. Dibujar en una hoja la plantilla de una cara a tamaño real. |
| 0:30 | La persona A arma la cara frontal acostada sobre la plantilla: 6 columnas y 3 vigas. |
| 0:30 | La persona B, al mismo tiempo, arma la cara trasera igual. |
| 1:15 | Poner una pinza de ropa en cada unión y dejar secar 30 min. Mientras, otros arman la mesa, el servo y el Arduino. |
| 1:45 | Pegar el cuadro de 4 vigas de la base sobre la plataforma. |
| 1:50 | Quitar las pinzas, levantar las dos caras y pegarlas a la base, usando una caja como escuadra. |
| 2:00 | Pegar las 6 vigas laterales que unen las dos caras, 2 por piso. |
| 2:30 | Pegar los 3 pisos de cartón. |
| 2:40 | Pegar 5 monedas al centro de cada piso, unos 50 g. |
| 3:00 | Pegar el acelerómetro MPU6050 en la azotea. |
| 5:00 | Con unas 2 horas de secado desde la última unión, probar. |

La animación paso a paso de este proceso está en la pestaña «Ver armado» del modelo 3D.

---

## 6. Varias torres iguales

**Cantidades aproximadas por número de torres (N):**

| Material | Cantidad |
|---|---|
| Palitos de paleta (con 15% de repuesto) | 30 × N × 1.15 (redondeado hacia arriba) |
| Cuadros de cartón 9 × 9 cm | 3 × N |
| Peso en monedas o rondanas | 150 g × N |
| Uniones que pegar | 32 × N |
| Abatelenguas, si llevan diagonales | 6 × N |
| Parejas sugeridas para 6 horas | N ÷ 2 (redondeado hacia arriba) |
| Pinzas de ropa | 12 por pareja |

Ejemplo con 3 torres: 104 palitos, 9 cartones, 450 g de peso, 96 uniones, 2 parejas y 24 pinzas.

**Para que todas salgan comparables:**
- Usar la misma plantilla para todas las caras.
- Aplicar el pegamento con la punta de un palillo, para que las gotas sean del mismo tamaño.
- Usar el mismo bote de pegamento para todas.
- Numerar cada torre y anotar la hora de su última unión.
- Probarlas con el mismo tiempo de secado, la misma amplitud y la misma frecuencia.

---

## 7. Cómo controlar y medir el deterioro

**Ajustes si la torre no se comporta como se espera:**
- Si se cae demasiado rápido: agregar diagonales en las caras que miran hacia el movimiento.
- Si no se cae nunca: pasar monedas de los pisos de abajo a los de arriba.
- Lo normal es que ceda el piso de abajo, porque carga más peso.

**Qué medir:**
- **Acelerómetro MPU6050** en la azotea, conectado al Arduino. Conforme se dañan las uniones, la estructura se vuelve más "floja" y su **frecuencia natural baja**. Es una medida real de daño.
- **Inclinación:** poner una regla o una hoja cuadriculada detrás del modelo y grabar video. Así se mide cuánto se inclina el último piso después de cada ronda.
- **Tiempo o ciclos hasta el colapso**, comparando distintas amplitudes, frecuencias o tipos de unión.
- **Resonancia:** las torres bajas resuenan con vibraciones rápidas y las altas con vibraciones lentas. Si la frecuencia del servo se acerca a la frecuencia natural de la torre, el deterioro se acelera mucho.

**Registro sugerido por prueba:** número de torre, hora de la última unión, amplitud, frecuencia, segundos hasta el colapso y piso que falló.

---

## 8. Modelo 3D interactivo

Enlace: https://claude.ai/artifact/KxPekG1xitPQ84WeC2Y4By

- **«Simular sismo»:** amplitud y frecuencia ajustables, presets (Leve, Moderado, Fuerte, Resonar), opción con diagonales, barras de daño por piso, frecuencia natural en vivo, la señal que mediría el acelerómetro y la animación del colapso.
- **«Ver armado»:** animación de los 11 pasos del método de las dos caras, con la hora de cada paso.
- También incluye la calculadora de materiales para varias torres y las notas sobre el pegamento.

La simulación es un modelo simplificado de 3 masas con uniones que pierden rigidez y efecto de la gravedad. Los tiempos reales van a variar según el pegamento y el secado, pero el comportamiento debería ser parecido.

---

## 9. Referencias

- [Development of a Low-Cost Single-Axis Shake Table Based on Arduino (SARSAR)](https://link.springer.com/doi/10.1007/s40799-018-0287-5): mesa de un eje con Arduino que reproduce sismos reales escalados. Videos en sarsar.net.
- [Prototipo didáctico de mesa vibradora con Arduino (UNACH)](https://espacioimasd.unach.mx/index.php/Inicio/article/view/223/738): mesa bidireccional con Arduino y motores a pasos, en español.
- [Shake table design (Michigan Tech, PDF)](https://cdn.serc.carleton.edu/files/teachearth/activities/shake_table_design.pdf): mesa económica para probar edificios de palitos de paleta.
- [Build & Test Earthquake Proof Buildings (Instructables)](https://www.instructables.com/Build-Test-Earthquake-Proof-Buildings-1/)
- [Shake It Up! Engineering for Seismic Waves (TeachEngineering)](https://www.teachengineering.org/activities/cub_seismicw_lesson01_activity1)
- [Structures Shaking During Earthquakes (University of Utah, PDF)](https://cmes.utah.edu/outreach/williamson_fellows_lessons/Structures%20in%20Earthquakes_%20teacher%20Guide.pdf): relación entre la altura y la frecuencia natural.

---

## 10. Pendientes

- Código del Arduino: servo con amplitud y frecuencia ajustables, lectura del MPU6050 y conexión con la app del mapa.
- Definir cuántas torres se harán y si llevarán diagonales.
