---
titulo: Arquitectura del sistema
tipo: sistema
estado: propuesta
tags: [arquitectura]
---
Dos piezas, igual que operaría en la vida real:

```
[Cámara + Jetson Nano]  →    Nube   →  [Plataforma web]
  nodo de campo:           guarda,       centro de mando:
  mide la vibración        compara,      mapa, alertas e
  en el lugar              avisa         informe de Claude
```

- Nodo de campo: [[nodo-jetson]]
- Centro de mando: [[plataforma-web]]
- Qué está listo: [[estado-prototipo]]

## Piezas
- **Jetson Nano:** computadora pequeña junto a la cámara; sigue los puntos del edificio y calcula su frecuencia en el lugar.
- **Supabase:** guarda las mediciones y actualiza el mapa en tiempo real.
- **Claude:** interpretación y redacción de diagnósticos e informes.
- **Web:** mapa + tablero para Protección Civil.
