-- 012: share an NCERT book with chosen members (admin decision, 10 Dec 2026).
-- A share is only a pointer: the NCERT file code (e.g. 'iebe102') and a title. No NCERT text and no PDF are stored.
-- The member's own phone fetches the PDF from ncert.nic.in (or the member downloads it there and opens it in ng),
-- reads it on the phone and lays it out with our recipe (book.json), exactly like a book they added themselves.
-- Who may share: the admin and teachers. To whom: approved members they pick.
-- Who sees a share: the member it was sent to, the sender and the admin. Nobody else.
-- Run after 011 in the Supabase SQL editor. Safe to run again.

create table if not exists public.book_shares (
  id         uuid primary key default gen_random_uuid(),
  from_id    uuid not null references public.profiles(id) on delete cascade,
  to_id      uuid not null references public.profiles(id) on delete cascade,
  file       text not null check (file ~ '^[a-z]{4}[0-9]{3}$'),
  title      text not null default '' check (char_length(title) <= 120),
  created_at timestamptz not null default now(),
  unique (to_id, file)
);
create index if not exists book_shares_to on public.book_shares (to_id);
alter table public.book_shares enable row level security;

drop policy if exists "book_shares: mine" on public.book_shares;
create policy "book_shares: mine" on public.book_shares for select
  using (to_id = auth.uid() or from_id = auth.uid() or public.is_admin());
drop policy if exists "book_shares: remove mine" on public.book_shares;
create policy "book_shares: remove mine" on public.book_shares for delete
  using (to_id = auth.uid() or from_id = auth.uid() or public.is_admin());
-- no insert / update policy: shares are made only through book_share() below
revoke insert, update on public.book_shares from anon, authenticated;

-- Members the admin or a teacher can share with (approved, not themselves), with whether they already have this file.
create or replace function public.book_share_pick(p_file text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_staff() then raise exception 'Only the admin and teachers can share books.'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('id', p.id, 'nickname', p.nickname, 'role', p.role, 'class', p.class,
             'shared', exists (select 1 from public.book_shares s where s.to_id = p.id and s.file = p_file))
           order by lower(p.nickname))
    from public.profiles p where p.status = 'approved' and p.id <> auth.uid()), '[]'::jsonb);
end $$;
revoke execute on function public.book_share_pick(text) from public, anon;
grant execute on function public.book_share_pick(text) to authenticated;

-- Share one NCERT file with the picked members. Returns how many new shares were made.
create or replace function public.book_share(p_file text, p_title text, p_to uuid[]) returns int
language plpgsql security definer set search_path = '' as $$
declare n int;
begin
  if not public.is_staff() then raise exception 'Only the admin and teachers can share books.'; end if;
  if coalesce(p_file, '') !~ '^[a-z]{4}[0-9]{3}$' then raise exception 'Not an NCERT file code.'; end if;
  if coalesce(array_length(p_to, 1), 0) > 200 then raise exception 'Pick at most 200 members at a time.'; end if;
  insert into public.book_shares (from_id, to_id, file, title)
    select auth.uid(), p.id, p_file, left(coalesce(p_title, ''), 120) from public.profiles p
    where p.id = any(coalesce(p_to, '{}')) and p.status = 'approved' and p.id <> auth.uid()
  on conflict (to_id, file) do nothing;
  get diagnostics n = row_count;
  return n;
end $$;
revoke execute on function public.book_share(text, text, uuid[]) from public, anon;
grant execute on function public.book_share(text, text, uuid[]) to authenticated;
