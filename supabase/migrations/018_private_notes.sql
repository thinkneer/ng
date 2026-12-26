-- 018: the private guide (admin request, 26 Dec 2026; #/guide). The repo and the site are public, so nothing the guide
-- says goes into them: its pages, the admin's questions and the answers live ONLY in this table.
-- Who sees it: the admin alone. A run answers questions with the run key of 015, through the functions below.
-- kind 'page' = a page of the guide (slug 'home' = its front page); kind 'ask' = something the admin wrote, and the answer.
-- Run after 015 in the Supabase SQL editor. Safe to run again.

create table if not exists public.private_notes (
  id         uuid primary key default gen_random_uuid(),
  kind       text not null check (kind in ('page', 'ask')),
  slug       text unique check (slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$' and char_length(slug) <= 60),
  section    text not null default '' check (char_length(section) <= 80),   -- the heading a page is listed under
  sort       int  not null default 100,
  title      text not null default '' check (char_length(title) <= 200),
  line       text not null default '' check (char_length(line) <= 300),     -- one line under the title in the list
  art        text not null default '' check (char_length(art) <= 60000),    -- our own SVG
  ask        text not null default '' check (char_length(ask) <= 2000),     -- what the admin wrote
  about      text not null default '' check (char_length(about) <= 60),     -- the slug of the page it was written on
  body       text not null default '' check (char_length(body) <= 60000),   -- the page, or the answer (Markdown)
  status     text not null default 'open' check (status in ('open', 'done')),
  created_by uuid references public.profiles(id) on delete set null default auth.uid(),
  created_at timestamptz not null default now(),
  done_at    timestamptz,
  check (kind = 'ask' or slug is not null),
  check (kind = 'page' or char_length(ask) > 0)
);
create index if not exists private_notes_open on public.private_notes (status, created_at) where kind = 'ask';
alter table public.private_notes enable row level security;
drop policy if exists "private notes: admin" on public.private_notes;
create policy "private notes: admin" on public.private_notes for all using (public.is_admin()) with check (public.is_admin());
revoke all on public.private_notes from anon;
grant select, insert, update, delete on public.private_notes to authenticated;

-- Everything, for the run: an answer builds on the pages and on what the admin wrote before.
create or replace function public.private_notes_for_run(p_key text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', n.id, 'kind', n.kind, 'slug', n.slug, 'section', n.section, 'sort', n.sort,
      'title', n.title, 'line', n.line, 'ask', n.ask, 'about', n.about, 'body', n.body, 'status', n.status, 'created_at', n.created_at)
      order by n.created_at, n.sort) from public.private_notes n), '[]'::jsonb);
end $$;
revoke execute on function public.private_notes_for_run(text) from public;
grant execute on function public.private_notes_for_run(text) to anon, authenticated;

-- Answer one open question.
create or replace function public.private_answer_by_run(p_key text, p_id uuid, p_body text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  if coalesce(trim(p_body), '') = '' then raise exception 'The answer is empty.'; end if;
  update public.private_notes set body = p_body, status = 'done', done_at = now() where id = p_id and kind = 'ask' and status = 'open';
  return found;
end $$;
revoke execute on function public.private_answer_by_run(text, uuid, text) from public;
grant execute on function public.private_answer_by_run(text, uuid, text) to anon, authenticated;

-- Add a page or replace the words of one (its drawing stays unless a new one is sent).
create or replace function public.private_page_by_run(p_key text, p_page jsonb) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  insert into public.private_notes as n (kind, slug, section, sort, title, line, art, body, status, done_at)
    values ('page', p_page->>'slug', coalesce(p_page->>'section', ''), coalesce((p_page->>'sort')::int, 100), coalesce(p_page->>'title', ''),
      coalesce(p_page->>'line', ''), coalesce(p_page->>'art', ''), coalesce(p_page->>'body', ''), 'done', now())
    on conflict (slug) do update set section = excluded.section, sort = excluded.sort, title = excluded.title, line = excluded.line,
      art = case when excluded.art <> '' then excluded.art else n.art end, body = excluded.body, done_at = now()
    where n.kind = 'page';
  return found;
end $$;
revoke execute on function public.private_page_by_run(text, jsonb) from public;
grant execute on function public.private_page_by_run(text, jsonb) to anon, authenticated;

notify pgrst, 'reload schema';
