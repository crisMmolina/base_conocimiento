---
titulo: Diagnóstico con Claude (Edge Function)
tipo: sistema
estado: pendiente
tags: [claude, supabase, riesgo]
---
`codigo/supabase/functions/diagnostico/index.ts`: recibe `{ id }` de un análisis.
- Si `es_base`, guarda la frecuencia en `edificios.frecuencia_base`.
- Si no, calcula el % de cambio contra la línea base, pide a Claude riesgo (verde/amarillo/rojo) + diagnóstico y actualiza la fila.

**Reglas de riesgo actuales:** caída >15% rojo; 5–15% amarillo; <5% o sin base verde.

Secrets: `ANTHROPIC_API_KEY`, `CLAUDE_MODEL` (opcional, default `claude-sonnet-5-5`).

**Falta:** informe para Protección Civil generado por Claude (lista priorizada). Parte de [[codigo-web-hackaton]]; alimenta [[plataforma-web]].
