-- 019: readers of the private guide (admin request, 26 Dec 2026). The admin picks a member or two in the guide itself; they
-- can read its PAGES and nothing else: never a question, an answer, or the list of readers. Who they are lives only here.
-- Run after 018 in the Supabase SQL editor. Safe to run again.

create table if not exists public.private_readers (
  user_id    uuid primary key references public.profiles(id) on delete cascade,
  created_at timestamptz not null default now()
);
alter table public.private_readers enable row level security;
drop policy if exists "private readers: admin" on public.private_readers;
create policy "private readers: admin" on public.private_readers for all using (public.is_admin()) with check (public.is_admin());
revoke all on public.private_readers from anon;
grant select, insert, delete on public.private_readers to authenticated;

-- May the signed-in member read the pages? Only while they are approved and on the list.
create or replace function public.reads_private() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.private_readers r join public.profiles p on p.id = r.user_id
    where r.user_id = auth.uid() and p.status = 'approved')
$$;
revoke execute on function public.reads_private() from public, anon;
grant execute on function public.reads_private() to authenticated;

drop policy if exists "private notes: readers" on public.private_notes;
create policy "private notes: readers" on public.private_notes for select to authenticated using (kind = 'page' and public.reads_private());

notify pgrst, 'reload schema';
