---
titulo: Cómo controlar y medir el deterioro
tipo: maqueta
estado: propuesta
tags: [maqueta, medicion, acelerometro]
---
## Ajustes si la torre no se comporta como se espera
- Si se cae demasiado rápido: agregar diagonales en las caras que miran hacia el movimiento.
- Si no se cae nunca: pasar monedas de los pisos de abajo a los de arriba.
- Lo normal es que ceda el piso de abajo, porque carga más peso.

## Qué medir
- **Acelerómetro MPU6050** en la azotea, conectado al Arduino. Conforme se dañan las uniones, la estructura se vuelve más "floja" y su **frecuencia natural baja** ([[frecuencia-natural]]). Es una medida real de daño, y sirve para comparar contra lo que mide la cámara, igual que [[validacion-phyphox]].
- **Inclinación:** poner una regla o una hoja cuadriculada detrás del modelo y grabar video. Así se mide cuánto se inclina el último piso después de cada ronda.
- **Tiempo o ciclos hasta el colapso**, comparando distintas amplitudes, frecuencias o tipos de unión.
- **Resonancia:** las torres bajas resuenan con vibraciones rápidas y las altas con vibraciones lentas. Si la frecuencia del servo se acerca a la frecuencia natural de la torre, el deterioro se acelera mucho ([[resonancia-edificios]]).

**Registro sugerido por prueba:** número de torre, hora de la última unión, amplitud, frecuencia, segundos hasta el colapso y piso que falló.

Para la [[torre-palitos]]. Complementa [[maqueta-medicion]].

Fuente: [Torre de palitos · mesa sísmica](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/torre-de-palitos-mesa-sismica.md)
