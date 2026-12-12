-- Pulso Urbano: correr completo en Supabase > SQL Editor

create table if not exists edificios (
  id uuid primary key default gen_random_uuid(),
  nombre text not null,
  lat double precision,
  lng double precision,
  pisos int,
  frecuencia_base double precision,
  created_at timestamptz default now()
);

create table if not exists analisis (
  id uuid primary key default gen_random_uuid(),
  edificio_id uuid references edificios(id) on delete set null,
  nombre text,
  lat double precision,
  lng double precision,
  es_base boolean default false,
  frecuencia double precision,
  amplitud double precision,
  fps double precision,
  espectro jsonb,
  cambio_pct double precision,
  riesgo text default 'pendiente',   -- pendiente | verde | amarillo | rojo
  diagnostico text,
  video_url text,
  created_at timestamptz default now()
);

-- Hackathon: acceso abierto con la anon key (NO usar así en producción)
alter table edificios enable row level security;
alter table analisis enable row level security;
create policy "leer edificios" on edificios for select using (true);
create policy "crear edificios" on edificios for insert with check (true);
create policy "leer analisis" on analisis for select using (true);
create policy "crear analisis" on analisis for insert with check (true);

-- Realtime para el mapa
alter publication supabase_realtime add table analisis;

-- Bucket público para los videos
insert into storage.buckets (id, name, public) values ('videos', 'videos', true)
on conflict (id) do nothing;
create policy "subir videos" on storage.objects for insert with check (bucket_id = 'videos');
create policy "ver videos" on storage.objects for select using (bucket_id = 'videos');

-- Edificios simulados para que el mapa no se vea vacío
insert into edificios (nombre, lat, lng, pisos, frecuencia_base) values
 ('Torre Insurgentes Sur', 19.3720, -99.1790, 12, 1.10),
 ('Multifamiliar Roma Nte', 19.4180, -99.1620, 6, 2.40),
 ('Edificio Narvarte', 19.3960, -99.1530, 5, 2.90),
 ('Unidad Tlatelolco', 19.4520, -99.1390, 14, 0.95);

insert into analisis (edificio_id, nombre, lat, lng, frecuencia, cambio_pct, riesgo, diagnostico)
select id, nombre, lat, lng,
  case nombre when 'Multifamiliar Roma Nte' then 1.85 when 'Edificio Narvarte' then 2.70 else frecuencia_base end,
  case nombre when 'Multifamiliar Roma Nte' then -22.9 when 'Edificio Narvarte' then -6.9 else 0 end,
  case nombre when 'Multifamiliar Roma Nte' then 'rojo' when 'Edificio Narvarte' then 'amarillo' else 'verde' end,
  case nombre
    when 'Multifamiliar Roma Nte' then 'Frecuencia natural bajó 23% respecto a su línea base: pérdida de rigidez significativa. Prioridad alta de inspección presencial. (Dato simulado)'
    when 'Edificio Narvarte' then 'Bajó 7%: cambio moderado, revisar en segunda ronda. (Dato simulado)'
    else 'Sin cambio relevante respecto a su línea base. (Dato simulado)' end
from edificios;
