-- 010_cleanup.sql — remove the Live quiz and the tables no screen uses (admin decision, 9 Dec 2026).
-- Run in the Supabase SQL editor AFTER the site update that removed the Live quiz screens is live.
-- Cannot be undone: live quiz rooms, players and answers, and the unused exams / exam_attempts /
-- shared_notes / comments tables are deleted with their rows. Nothing in the app reads them any more.

begin;

-- 1. Students' detail page no longer lists live quizzes: same function as 004, without 'quizzes'.
create or replace function public.student_detail(p_student uuid) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare v_admin boolean := public.is_admin(); s public.profiles; v jsonb;
begin
  if not (v_admin or public.teaches(p_student)) then raise exception 'This student is not in your groups.'; end if;
  select * into s from public.profiles where id = p_student;
  if s.id is null then raise exception 'No such student.'; end if;
  select jsonb_build_object(
    'id', s.id, 'nickname', s.nickname, 'role', s.role, 'status', s.status, 'class', s.class, 'stream', s.stream, 'subjects', to_jsonb(s.subjects),
    'summary', sp.summary, 'synced', sp.updated_at,
    'groups', coalesce((
      select jsonb_agg(jsonb_build_object('id', g.id, 'name', g.name, 'teacher', t.nickname) order by lower(g.name))
      from public.group_members gm join public.groups g on g.id = gm.group_id join public.profiles t on t.id = g.teacher_id
      where gm.student_id = s.id and (v_admin or g.teacher_id = auth.uid())), '[]'::jsonb)
  ) into v
  from (select 1) one left join public.student_progress sp on sp.user_id = s.id;
  return v;
end $$;
revoke execute on function public.student_detail(uuid) from public, anon;
grant execute on function public.student_detail(uuid) to authenticated;

-- 2. Live quiz: functions, realtime, tables.
do $$ begin
  begin alter publication supabase_realtime drop table public.live_rooms, public.live_players, public.live_answers; exception when others then null; end;
end $$;
drop function if exists public.live_create cascade;
drop function if exists public.live_join cascade;
drop function if exists public.live_next cascade;
drop function if exists public.live_reveal cascade;
drop function if exists public.live_end cascade;
drop function if exists public.live_tally cascade;
drop function if exists public.live_answered cascade;
drop function if exists public.live_new_code cascade;
drop table if exists public.live_answers cascade;
drop table if exists public.live_players cascade;
drop table if exists public.live_keys cascade;
drop table if exists public.live_rooms cascade;

-- 3. Tables that never got a screen (exam marks stay on students' phones and in the progress summary).
drop table if exists public.exam_attempts cascade;
drop function if exists public.exam_attempt_guard cascade;
drop table if exists public.exams cascade;
drop table if exists public.comments cascade;
drop table if exists public.shared_notes cascade;

commit;
