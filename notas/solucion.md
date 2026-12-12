---
titulo: La solución
tipo: concepto
estado: referencia
tags: [solucion]
---
Un sistema que convierte una cámara en un sensor estructural:

1. **Mide** el "pulso" de un edificio: su frecuencia natural de vibración, a partir de video ([[frecuencia-natural]]).
2. **Registra una línea base** del edificio sano.
3. **Después de un sismo**, vuelve a medir y compara. Si la frecuencia bajó, el edificio perdió rigidez → posible daño.
4. **Claude** traduce los números a un diagnóstico claro y prioriza qué edificios revisar ([[diagnostico-claude]]).
5. **Un mapa en tiempo real** muestra la ciudad en verde / amarillo / rojo para Protección Civil ([[plataforma-web]]).

**Es una herramienta de tamizaje para priorizar inspecciones. No sustituye la revisión de un ingeniero estructural ni certifica que un edificio sea seguro.** Ver [[limites]].

Cómo se implementa: [[arquitectura]].
