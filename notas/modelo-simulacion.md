---
titulo: Modelo de simulación del sismo (ilustrativo)
tipo: ciencia
estado: propuesta
tags: [simulacion, modelo]
---
1. **Entradas:** epicentro, profundidad, magnitud y velocidad de reproducción.
2. **Por cada edificio, calcular una vez:** cuándo le llega la onda S ([[ondas-p-s]]), su intensidad (atenuación por distancia × factor del suelo × resonancia, con tope; [[suelo-cdmx]], [[resonancia-edificios]]) y la duración según magnitud y suelo.
3. **Atenuación:** fórmula tipo `log10(PGA) = a + b·M − c·log10(R + d)`, con coeficientes calibrados contra la red acelerográfica de la ciudad.
4. **Movimiento del techo:** `x(t) = k · PGA_sitio · A · e(t) · sin(2πt / Tb)`, donde e(t) sube en 2 s, se mantiene y decae. La base queda fija y el techo se mueve al máximo.
5. **Animación:** todo precalculado y movido por un solo reloj, para que pantalla, narración y maqueta vayan sincronizadas.
6. **Mensaje obligatorio:** la narración debe decir que el modelo es ilustrativo, no un mapa de daños ([[limites]], [[narracion-cues]]).

El mismo cálculo da el movimiento que se manda a la mesa: [[maqueta-sincronizada]]. Parte de [[simulacion-sismo-cdmx]].

Fuente: [Simulación de sismo en CDMX con maqueta física](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/simulacion-sismo-cdmx.md)
