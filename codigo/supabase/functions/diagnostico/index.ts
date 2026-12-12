// Edge Function: recibe { id } de un análisis, compara contra la línea base y pide diagnóstico a Claude.
import { createClient } from "npm:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
};

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  try {
    const { id } = await req.json();
    const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

    const { data: a, error } = await sb.from("analisis").select("*").eq("id", id).single();
    if (error || !a) throw new Error("análisis no encontrado");

    let base: number | null = null;
    let edificio: any = null;
    if (a.edificio_id) {
      const r = await sb.from("edificios").select("*").eq("id", a.edificio_id).single();
      edificio = r.data;
      base = edificio?.frecuencia_base ?? null;
    }

    // Si es línea base, se guarda en el edificio y no hay comparación
    if (a.es_base && a.edificio_id) {
      await sb.from("edificios").update({ frecuencia_base: a.frecuencia }).eq("id", a.edificio_id);
      base = null;
    }

    const cambio = base ? ((a.frecuencia - base) / base) * 100 : null;

    const prompt = `Eres un asistente de ingeniería estructural para Protección Civil de la CDMX.
Analizamos con video la vibración de una estructura (método: seguimiento de puntos + FFT).
Principio: si la frecuencia natural BAJA respecto a la línea base, la estructura perdió rigidez (posible daño).

Datos:
- Estructura: ${a.nombre ?? edificio?.nombre ?? "sin nombre"}
- Frecuencia dominante medida: ${a.frecuencia?.toFixed(2)} Hz (amplitud relativa ${a.amplitud?.toFixed(3)})
- FPS del video: ${a.fps?.toFixed(1)}
- ¿Es medición de línea base?: ${a.es_base ? "sí" : "no"}
- Frecuencia base registrada: ${base ? base.toFixed(2) + " Hz" : "no hay"}
- Cambio vs base: ${cambio !== null ? cambio.toFixed(1) + "%" : "n/a"}

Reglas de riesgo: caída >15% = rojo; 5-15% = amarillo; <5% o sin base = verde.
Si la frecuencia medida es mayor a la mitad de los FPS, advierte que la medición puede no ser confiable.

Responde SOLO un JSON: {"riesgo":"verde|amarillo|rojo","diagnostico":"máx 3 frases en español claro, con recomendación concreta. Aclara que es tamizaje, no sustituye inspección de un ingeniero."}`;

    const res = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: {
        "x-api-key": Deno.env.get("ANTHROPIC_API_KEY")!,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
      },
      body: JSON.stringify({
        model: Deno.env.get("CLAUDE_MODEL") ?? "claude-sonnet-5-5",
        max_tokens: 400,
        messages: [{ role: "user", content: prompt }],
      }),
    });
    const j = await res.json();
    const texto: string = j?.content?.[0]?.text ?? "";
    let out = { riesgo: "verde", diagnostico: texto || "Sin diagnóstico" };
    try { out = JSON.parse(texto.slice(texto.indexOf("{"), texto.lastIndexOf("}") + 1)); } catch { /* usa texto */ }

    await sb.from("analisis").update({
      riesgo: out.riesgo, diagnostico: out.diagnostico, cambio_pct: cambio,
    }).eq("id", id);

    return new Response(JSON.stringify({ ...out, cambio_pct: cambio }), {
      headers: { ...cors, "content-type": "application/json" },
    });
  } catch (e) {
    return new Response(JSON.stringify({ error: String(e) }), {
      status: 500, headers: { ...cors, "content-type": "application/json" },
    });
  }
});
