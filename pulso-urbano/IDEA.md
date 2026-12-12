# Pulso Urbano

> Le tomamos el pulso a los edificios de la CDMX con una cámara. Después de un sismo, te decimos cuáles revisar primero.

Presentación: **domingo 13 de diciembre de 2026, ante la Jefa de Gobierno, Clara Brugada.**

---

## 1. El problema

- Después de un sismo fuerte (19S 2017) hay **miles de edificios por revisar y pocos ingenieros**. La revisión tarda días; la gente no sabe si puede volver a su casa.
- El monitoreo estructural actual usa **sensores pegados al edificio** (acelerómetros): caros, difíciles de instalar y mantener. Casi ningún edificio de la ciudad los tiene.
- Mientras tanto, la CDMX ya tiene **miles de cámaras** (C5) grabando la ciudad 24/7.

## 2. La solución

Un sistema que convierte una cámara en un sensor estructural:

1. **Mide** el "pulso" de un edificio: su frecuencia natural de vibración, a partir de video.
2. **Registra una línea base** del edificio sano.
3. **Después de un sismo**, vuelve a medir y compara. Si la frecuencia bajó, el edificio perdió rigidez → posible daño.
4. **Claude** traduce los números a un diagnóstico claro y prioriza qué edificios revisar.
5. **Un mapa en tiempo real** muestra la ciudad en verde / amarillo / rojo para Protección Civil.

**Es una herramienta de tamizaje para priorizar inspecciones. No sustituye la revisión de un ingeniero estructural ni certifica que un edificio sea seguro.**

## 3. La ciencia (explicada simple)

- Todo edificio vibra a una frecuencia propia, como una cuerda de guitarra tiene su nota.
- **Analogía:** si una cuerda se afloja, suena más grave. Si un edificio se daña (columnas fisuradas, uniones rotas), pierde rigidez y **"suena más grave": su frecuencia baja.**
- Esto es un principio estándar del monitoreo estructural; normalmente se mide con acelerómetros.
- Medirlo con video ya está validado en investigación: el MIT publicó métodos donde cada pixel funciona como sensor, y estudios en mesa vibratoria muestran que la caída de frecuencia medida por video se asocia con el daño acumulado.
- **Lo nuevo:** nadie lo ha convertido en una herramienta para una ciudad.

## 4. Cómo funciona el sistema

Dos piezas, igual que operaría en la vida real:

```
[Cámara + Jetson Nano]  →  Supabase  →  [Plataforma web]
  nodo de campo:           guarda,       centro de mando:
  mide la vibración        compara,      mapa, alertas e
  en el lugar              avisa         informe de Claude
```

### 4.1 Nodo de campo (Jetson Nano + cámara)
- Sigue puntos del edificio (uno por piso) frame por frame.
- Calcula la frecuencia de cada piso con FFT.
- Compensa el movimiento de la cámara (ver sección 5).
- Envía los resultados a Supabase.
- Muestra una **vista en vivo**: imagen con los puntos marcados y la gráfica de vibración en tiempo real.
- Procesa en el lugar: no manda video a la nube, solo números (barato y respeta la privacidad).

### 4.2 Plataforma web (centro de mando)
Pensada para Protección Civil / C5 (pantallas grandes, no celular):
- **Mapa de CDMX** con edificios por color, en tiempo real.
- **Ficha de cada edificio:** frecuencia base, historial, gráfica antes/después, video.
- **Alerta post-sismo:** "estos edificios cambiaron, revísalos en este orden".
- **Informe de Claude:** reporte listo para Protección Civil con prioridades y recomendaciones.

### 4.3 Stack
- **Jetson Nano:** Python, OpenCV (seguimiento Lucas-Kanade), NumPy (FFT).
- **Supabase:** base de datos, Storage (clips), Realtime (mapa en vivo), Edge Functions (llamada a Claude).
- **Claude:** interpretación y redacción de diagnósticos e informes.
- **Web:** mapa (Leaflet) + tablero.

## 5. El reto: "¿y si la cámara también tiembla?"

Es la primera objeción que va a hacer cualquiera. Nuestra respuesta, en capas:

1. **Medir antes y después, no durante.** Lo que importa es comparar el edificio en calma (vibración diaria de viento y tráfico) antes y después del sismo. Cuando ya pasó, la cámara está quieta.
2. **Puntos de referencia fijos.** Además del edificio, se siguen puntos que no deberían moverse (suelo, base, edificio lejano). Si "se mueven" en la imagen, es la cámara: ese movimiento se calcula (traslación + rotación) y se resta.
3. **Movimiento relativo entre pisos.** Se mide cuánto se mueve un piso respecto al de abajo. El movimiento de la cámara afecta a todos por igual y se cancela. Además, el desplazamiento entre pisos es lo que más se relaciona con el daño.
4. **Sensor en la cámara (visión).** Un acelerómetro/giroscopio barato en el nodo registra el movimiento de la cámara para restarlo. Ya existen prototipos de investigación así.
5. **Separación por frecuencias.** El poste de la cámara vibra a su propia frecuencia; si aparece igual en los puntos fijos y en el edificio, se identifica y descarta.

**En el prototipo del domingo están implementadas la 2 y la 3.** Prueba sintética: con la cámara moviéndose más que el edificio, la medición cruda marca la frecuencia de la cámara (1.3 Hz) y la compensada recupera la del edificio (4.2 Hz).

**Momento de la demo:** se mueve el tripié a propósito; la señal cruda se vuelve loca y la compensada sigue marcando la misma frecuencia.

## 6. La demo

### Opción A: con maqueta (ideal)
- 2 edificios de cortante (2 y 4 pisos): pisos rígidos (MDF / cartón gris), columnas flexibles (reglas o segueta), monedas como peso, objetivo 2–6 Hz.
- Daño repetible: diagonales de refuerzo removibles o tornillos aflojados.
- Marcadores de color por piso, fondo liso, buena luz, cámara en tripié.
- **Validación:** celular con la app phyphox pegado al último piso. "La cámara mide 4.21 Hz, el acelerómetro 4.18 Hz."

### Opción B: sin maqueta
- **Medición de campo en CDMX:** un puente peatonal, poste o espectacular medido con la Jetson el sábado. "Esto lo medimos ayer en…"
- **Videos de mesa vibratoria** de universidades: edificio sano vs dañado.
- **Regla en vivo** sujeta a la mesa: "edificio de un piso"; con una moneda en la punta baja la frecuencia.

### Guion (≈ 3–5 min)
1. **Gancho:** 19S, edificios esperando días a ser revisados.
2. **La idea en una frase** + analogía de la guitarra.
3. **Demo en vivo:** medición del edificio sano → verde en el mapa.
4. **"Sismo" + daño** → la frecuencia baja → rojo + diagnóstico de Claude.
5. **Objeción resuelta:** movemos la cámara y la medición compensada se mantiene.
6. **Validación:** cámara vs acelerómetro / medición real en campo.
7. **Visión** (sección 7) y **lo que pedimos** (sección 8).

## 7. Visión

- **Red de cámaras del C5:** cada edificio prioritario tiene su "pulso" registrado de forma pasiva y continua.
- **Después de un sismo:** mapa de prioridades en **minutos**, no días.
- **Integración con la alerta sísmica:** suena la alerta → pasa el sismo → Protección Civil ya tiene la lista.
- **App para brigadistas y ciudadanos:** grabar un edificio con el celular tras un sismo para analizarlo.
- **Prioridad:** escuelas, hospitales, multifamiliares y edificios dañados en 2017.

## 8. Lo que proponemos al Gobierno de la CDMX

- **Piloto** con un número pequeño de edificios públicos (escuelas, hospitales) durante unos meses.
- **Acceso controlado** a cámaras del C5 que apunten a esos edificios.
- **Vinculación** con Protección Civil y con especialistas (por ejemplo, Instituto de Ingeniería de la UNAM) para validar contra instrumentación real.

## 9. Límites (decirlos nos da credibilidad)

- Es **tamizaje**, no diagnóstico estructural definitivo.
- Falta **validación en edificios reales** contra acelerómetros; eso es justo lo que propone el piloto.
- Depende de condiciones de video: vista despejada, luz, cámara estable, resolución y FPS suficientes.
- La compresión de video de cámaras existentes puede reducir la precisión; hay que medirlo en el piloto.
- Privacidad: el nodo procesa localmente y solo envía mediciones, no video de personas.

## 10. Plan hacia el domingo

| Día | Qué |
|---|---|
| **Viernes** | Nodo Jetson (seguimiento + compensación + FFT + vista en vivo). Compra y armado de la maqueta. Primera prueba sano vs dañado. |
| **Sábado** | Validación con phyphox. Plataforma web (mapa, ficha, informe de Claude). Medición de campo (plan B). Slides y guion. |
| **Domingo** | Ensayos completos, plan B grabado (video de la demo por si algo falla). |

### Equipo (5)
1. **Maqueta (2):** compra, armado, calibración de frecuencia, validación con phyphox.
2. **Jetson (1):** cámara, seguimiento, compensación, FFT, envío a Supabase, vista en vivo.
3. **Plataforma (1):** Supabase, mapa, fichas, Edge Function con Claude, informe.
4. **Narrativa (1):** slides, guion, datos del 19S, propuesta al gobierno, ensayos.

## 11. Pitch en una frase

> "Después del 19S, miles de edificios esperaron días a ser revisados. Pulso Urbano le toma el pulso a un edificio solo con una cámara; si cambió después de un sismo, te dice cuál revisar primero. La ciencia ya existe en papers: nosotros la convertimos en una herramienta para la ciudad."
