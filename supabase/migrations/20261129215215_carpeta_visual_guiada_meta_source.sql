create or replace function public.cargar_carpetas(p_token text, p jsonb)
returns text
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  t uuid;
  k text;
  nv jsonb;
  paso uuid;
  cons jsonb;
  items jsonb;
  cnt int := 0;
  c jsonb;
begin
  if p_token is null or p_token not in (select valor from gen_config where clave in ('token', 'medio_token')) then
    raise exception 'token inválido';
  end if;
  select id into t
  from topics
  where subject_id = (p->>'subject_id')::uuid
    and position = (p->>'tema')::int
    and coalesce(solo_para, '') <> 'internacional'
  limit 1;
  if t is null then raise exception 'No existe la misión % en esa materia', p->>'tema'; end if;

  for k, nv in select * from jsonb_each(coalesce(p->'niveles', '{}'::jsonb)) loop
    cons := coalesce(nv->'carpeta', '[]'::jsonb);
    if jsonb_typeof(cons) <> 'array' or jsonb_array_length(cons) = 0 then continue; end if;
    select s.id into paso
    from lesson_steps s
    join lessons l on l.id = s.lesson_id
    where l.topic_id = t and l.position = private.pos_nivel(p, k) and s.step_type = 'pdf'
    limit 1;
    if paso is null then continue; end if;

    items := (
      select jsonb_agg(jsonb_build_object(
        'acepta', coalesce(nv->'respuestas_carpeta'->(i - 1), '[]'::jsonb),
        'solucion', coalesce(nv->'soluciones'->'carpeta'->>(i - 1), '')
      ))
      from generate_series(1, jsonb_array_length(cons)) i
    );
    select coalesce(meta, '{}'::jsonb) into c from lesson_steps where id = paso;
    c := c || jsonb_build_object('carpeta', cons);
    if nv ? 'carpeta_neutro' then c := c || jsonb_build_object('carpeta_neutro', nv->'carpeta_neutro'); end if;
    update lesson_steps set meta = c where id = paso;

    insert into carpeta_claves (lesson_step_id, items, updated_at)
    values (paso, items, now())
    on conflict (lesson_step_id) do update
      set items = excluded.items, updated_at = now();
    cnt := cnt + 1;
  end loop;
  return 'carpetas cargadas: ' || cnt;
end
$function$;