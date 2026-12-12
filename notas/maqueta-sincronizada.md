---
titulo: Maqueta sincronizada con la simulación
tipo: maqueta
estado: propuesta
tags: [maqueta, mesa, sincronizacion]
---
- **Principio:** la web calcula de antemano el movimiento del suelo en el punto que representa la maqueta y se lo manda a la mesa **antes** de empezar. Así no hay transmisión en tiempo real ni desfase ([[modelo-simulacion]]).

| Mecanismo | Pros | Contras |
|---|---|---|
| Motor con masa excéntrica | Barato y rápido | La frecuencia queda atada a la intensidad |
| **Plataforma en riel con servo o stepper (recomendado)** | Amplitud y frecuencia independientes | Más piezas |
| Shaker electrodinámico | Puede reproducir registros reales | Más caro |

- **Frecuencias objetivo:** unos 2 Hz o más en lomas, menos de 1 Hz en lago ([[suelo-cdmx]]).
- **Protocolo:**
  1. **Preparar:** mandar a la mesa el movimiento completo (o solo amplitud, frecuencia y cómo sube, se mantiene y baja).
  2. **Arrancar:** una señal de inicio; la mesa lleva su propio reloj.
  3. **Medir:** un acelerómetro (por ejemplo un MPU6050) manda de vuelta lo que de verdad midió ([[medir-deterioro]]).
- **Conexión:** por USB desde Chrome o por WiFi con un ESP32.
- **Seguridad:** límites de recorrido y aceleración, botón físico de paro y arranque suave. La amplitud real se escala al recorrido de la mesa, y la narración lo debe aclarar.

Mesa candidata: [[mesa-servo]]. Alternativas: [[mesa-de-sismo]], [[arduino-l298n]]. Parte de [[simulacion-sismo-cdmx]].

Fuente: [Simulación de sismo en CDMX con maqueta física](https://github.com/devmoraless/base_conocimiento/blob/main/fuentes/simulacion-sismo-cdmx.md)
