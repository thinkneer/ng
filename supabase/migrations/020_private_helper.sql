-- 020: the private guide's days and its daily helper (admin requests, 26 Dec 2026). Rows of kind 'ask' whose 'about' is
--   'start' = the answers given the first time · 'day:<date>' = a day's note · 'week:<date>' = a weekly check
--   'plan:<date>' = the plan from that date on, written by the nightly run
-- A reader (019) the admin marks as helper sees these and saves the first three. Still never: the admin's questions, their
-- answers, or who else reads.
-- Run after 019 in the Supabase SQL editor. Safe to run again.

alter table public.private_readers add column if not exists helps boolean not null default false;
grant update (helps) on public.private_readers to authenticated; -- rows: still the admin's policy of 019

create or replace function public.helps_private() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.private_readers r join public.profiles p on p.id = r.user_id
    where r.user_id = auth.uid() and r.helps and p.status = 'approved')
$$;
revoke execute on function public.helps_private() from public, anon;
grant execute on function public.helps_private() to authenticated;

create or replace function public.private_is_daily(p_about text) returns boolean
language sql immutable set search_path = '' as $$ select p_about ~ '^(start|(day|week|plan):\d{4}-\d\d-\d\d)$' $$;

drop policy if exists "private notes: helper" on public.private_notes;
create policy "private notes: helper" on public.private_notes for select to authenticated
  using (kind = 'ask' and public.private_is_daily(about) and public.helps_private());

-- Room for a long note pasted whole.
alter table public.private_notes drop constraint if exists private_notes_ask_check;
alter table public.private_notes add constraint private_notes_ask_check check (char_length(ask) <= 20000);

-- One row for each 'about': writing again changes it.
create or replace function public.private_put(p_about text, p_ask text, p_body text, p_status text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  perform pg_advisory_xact_lock(hashtext('private:' || p_about));
  update public.private_notes set ask = p_ask, body = p_body, status = p_status, done_at = case when p_status = 'done' then now() end
    where kind = 'ask' and about = p_about;
  if not found then insert into public.private_notes (kind, about, ask, body, status) values ('ask', p_about, p_ask, p_body, p_status); end if;
end $$;
revoke execute on function public.private_put(text, text, text, text) from public, anon, authenticated;

-- The admin or the helper saves the first answers, a day or a weekly check; it is open until the nightly run has read it.
create or replace function public.private_note_save(p_about text, p_text text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if not coalesce(public.is_admin() or public.helps_private(), false) then raise exception 'Not allowed.'; end if;
  if p_about is null or not public.private_is_daily(p_about) or p_about like 'plan:%' then raise exception 'Not a note of the days.'; end if;
  if p_about <> 'start' and right(p_about, 10)::date not between current_date - 7 and current_date + 1 then raise exception 'That day cannot be changed now.'; end if;
  if coalesce(trim(p_text), '') = '' or char_length(p_text) > 20000 then raise exception 'The note is empty or too long.'; end if;
  perform public.private_put(p_about, p_text, '', 'open');
end $$;
revoke execute on function public.private_note_save(text, text) from public, anon;
grant execute on function public.private_note_save(text, text) to authenticated;

-- The nightly run writes the plan from a date on; what it has read is closed.
create or replace function public.private_plan_by_run(p_key text, p_date date, p_body text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  if p_date is null or coalesce(trim(p_body), '') = '' then raise exception 'The plan is empty.'; end if;
  perform public.private_put('plan:' || to_char(p_date, 'YYYY-MM-DD'), 'Plan', p_body, 'done');
  update public.private_notes set status = 'done', done_at = now() where kind = 'ask' and status = 'open' and public.private_is_daily(about);
end $$;
revoke execute on function public.private_plan_by_run(text, date, text) from public;
grant execute on function public.private_plan_by_run(text, date, text) to anon, authenticated;

-- The admin's first notes, when they were sent in a chat instead: added to what is there.
create or replace function public.private_start_by_run(p_key text, p_text text) returns void
language plpgsql security definer set search_path = '' as $$
declare old text;
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  if coalesce(trim(p_text), '') = '' then raise exception 'The note is empty.'; end if;
  select ask into old from public.private_notes where kind = 'ask' and about = 'start';
  perform public.private_put('start', trim(p_text) || coalesce(E'\n\n' || old, ''), '', 'open');
end $$;
revoke execute on function public.private_start_by_run(text, text) from public;
grant execute on function public.private_start_by_run(text, text) to anon, authenticated;

notify pgrst, 'reload schema';
