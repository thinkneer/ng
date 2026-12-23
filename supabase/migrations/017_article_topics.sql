-- 017: a topic for each pasted link (admin request, 23 Dec 2026: "my articles too shall appear in this ... these link articles
-- only for me"). The daily read (#/topics) sorts the admin's links into the same topics as the free articles, on the admin's
-- screen only. The row-level security of 016 is unchanged: only the admin reads or writes this table.
-- Run after 016 in the Supabase SQL editor. Safe to run again.

alter table public.articles add column if not exists topic text not null default '' check (topic ~ '^[a-z-]{0,30}$');
-- true = the admin chose the topic by hand; the run never changes it
alter table public.articles add column if not exists topic_fixed boolean not null default false;

-- Every link with its topic and the start of its text, for the run's topic check.
create or replace function public.article_topics_for_run(p_key text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', a.id, 'title', a.title, 'topic', a.topic, 'fixed', a.topic_fixed,
      'start', left(coalesce((select string_agg(b->>'t', ' ') from (select b from jsonb_array_elements(a.page->'blocks') with ordinality as x(b, i) order by i limit 6) s), a.body), 900))
      order by a.created_at) from public.articles a), '[]'::jsonb);
end $$;
revoke execute on function public.article_topics_for_run(text) from public;
grant execute on function public.article_topics_for_run(text) to anon, authenticated;

-- Put one link under a topic, unless the admin chose its topic by hand.
create or replace function public.article_topic_by_run(p_key text, p_id uuid, p_topic text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  update public.articles set topic = p_topic where id = p_id and not topic_fixed;
  return found;
end $$;
revoke execute on function public.article_topic_by_run(text, uuid, text) from public;
grant execute on function public.article_topic_by_run(text, uuid, text) to anon, authenticated;

notify pgrst, 'reload schema';
