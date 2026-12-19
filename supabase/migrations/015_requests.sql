-- 015: read and request (admin decision, 19 Dec 2026). Nothing new is written until the admin asks for it:
-- the admin reads a chapter, taps "Request next chapter" (or "Request" on a chapter still to come, or on a book
-- suggested at the end of a finished book), or asks for an upgrade to a written chapter or book in his own words,
-- and a scheduled run every 4 hours builds what is open, oldest first.
-- A request holds only what to build (class, subject, chapter or a book's name) and an optional short note.
-- Who sees requests: the admin alone. The scheduled run reads them with a run key (only its SHA-256 is stored here;
-- the key itself is kept privately with the scheduled task), through the two functions at the end.
-- Run after 014 in the Supabase SQL editor. Safe to run again.

create table if not exists public.requests (
  id         uuid primary key default gen_random_uuid(),
  kind       text not null check (kind in ('chapter', 'upgrade', 'book', 'suggest')),
  class      text not null default '' check (char_length(class) <= 20),
  stream     text not null default '' check (char_length(stream) <= 30),
  subject    text not null default '' check (char_length(subject) <= 60),
  chapter    text not null default '' check (char_length(chapter) <= 60),
  ref        text not null default '' check (char_length(ref) <= 160),  -- where it came from: "<book key>#<suggestion id>"
  title      text not null check (char_length(title) between 1 and 200),
  note       text not null default '' check (char_length(note) <= 500),
  status     text not null default 'open' check (status in ('open', 'done', 'discarded')),
  result     text not null default '' check (char_length(result) <= 300), -- the run's one line and the app route it built
  created_by uuid references public.profiles(id) on delete set null default auth.uid(),
  created_at timestamptz not null default now(),
  done_at    timestamptz
);
create index if not exists requests_open on public.requests (status, created_at);
-- one live request per chapter / suggestion (a discarded or finished one may be asked again); upgrades may pile up
create unique index if not exists requests_one_open on public.requests (kind, class, subject, chapter, ref) where status = 'open' and kind <> 'upgrade';
alter table public.requests enable row level security;

drop policy if exists "requests: admin reads" on public.requests;
create policy "requests: admin reads" on public.requests for select using (public.is_admin());
drop policy if exists "requests: admin adds" on public.requests;
create policy "requests: admin adds" on public.requests for insert with check (public.is_admin());
drop policy if exists "requests: admin changes" on public.requests;
create policy "requests: admin changes" on public.requests for update using (public.is_admin()) with check (public.is_admin());
drop policy if exists "requests: admin removes" on public.requests;
create policy "requests: admin removes" on public.requests for delete using (public.is_admin());

-- The scheduled run's key: only a SHA-256 of it, readable by nobody through the API.
create table if not exists public.run_keys (name text primary key, key_hash text not null);
alter table public.run_keys enable row level security;
revoke all on public.run_keys from anon, authenticated;
insert into public.run_keys (name, key_hash)
  values ('requests', 'c123365afef4fe192254a6fc62aedd4be7b0cfe4c002dbdfb501dc7890c04c86')
  on conflict (name) do update set key_hash = excluded.key_hash;

create or replace function public.run_key_ok(p_key text) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.run_keys k
    where k.name = 'requests' and k.key_hash = encode(pg_catalog.sha256(convert_to(coalesce(p_key, ''), 'UTF8')), 'hex'))
$$;
revoke execute on function public.run_key_ok(text) from public, anon, authenticated;

-- The open requests, oldest first (for the scheduled run).
create or replace function public.requests_for_run(p_key text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', r.id, 'kind', r.kind, 'class', r.class, 'stream', r.stream,
      'subject', r.subject, 'chapter', r.chapter, 'ref', r.ref, 'title', r.title, 'note', r.note, 'result', r.result,
      'created_at', r.created_at)
      order by r.created_at)
    from public.requests r where r.status = 'open'), '[]'::jsonb);
end $$;
revoke execute on function public.requests_for_run(text) from public;
grant execute on function public.requests_for_run(text) to anon, authenticated;

-- Mark one open request done, with a line on what was built (for the scheduled run, after its PR is merged).
create or replace function public.request_done_by_run(p_key text, p_id uuid, p_result text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  update public.requests set status = 'done', done_at = now(), result = left(coalesce(p_result, ''), 300)
    where id = p_id and status = 'open';
  return found;
end $$;
revoke execute on function public.request_done_by_run(text, uuid, text) from public;
grant execute on function public.request_done_by_run(text, uuid, text) to anon, authenticated;

-- A request too big for one run stays open: the run writes how far it got, and the next run carries on from there.
create or replace function public.request_progress_by_run(p_key text, p_id uuid, p_result text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  update public.requests set result = left(coalesce(p_result, ''), 300) where id = p_id and status = 'open';
  return found;
end $$;
revoke execute on function public.request_progress_by_run(text, uuid, text) from public;
grant execute on function public.request_progress_by_run(text, uuid, text) to anon, authenticated;
