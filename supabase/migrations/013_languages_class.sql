-- 013: the Language Foundations class (admin decision, 12 Dec 2026).
-- Grammar and craft books for any reader: हिन्दी भाषा की नींव first, English later.
-- Class id 'languages', stream 'general' (no streams).
-- Lets the admin create Language Foundations members (admin_create_user) and teachers make groups for it (group_save).
-- Same functions as 011 with 'languages' added to the allowed classes; nothing else changes.
-- Optional: run after 012 in the Supabase SQL editor. The book reads fine without it.

create or replace function public.admin_create_user(
  p_nickname text, p_password text,
  p_role text default 'student', p_class text default '12', p_stream text default 'science', p_subjects text[] default '{}'
) returns uuid
language plpgsql security definer set search_path = '' as $$
declare
  v_id uuid := gen_random_uuid();
  v_nick text := trim(coalesce(p_nickname, ''));
  v_email text;
  v_role text := coalesce(nullif(p_role, ''), 'student');
  v_class text := coalesce(nullif(p_class, ''), '12');
  v_stream text := coalesce(nullif(p_stream, ''), case when coalesce(nullif(p_class, ''), '12') in ('9','10','hvac','feynman','ielts','languages') then 'general' else 'science' end);
begin
  if not public.is_admin() then raise exception 'Only the admin can create members.'; end if;
  if v_nick !~ '^[A-Za-z0-9_]{3,20}$' then raise exception 'Username: 3–20 letters, digits or _ (no spaces).'; end if;
  v_email := lower(v_nick) || '@users.ng.local';
  if exists (select 1 from public.profiles p where lower(p.nickname) = lower(v_nick))
     or exists (select 1 from auth.users u where lower(u.email) = v_email) then raise exception 'That username is taken.'; end if;
  if char_length(coalesce(p_password, '')) < 8 or p_password !~ '[A-Za-z]' or p_password !~ '[0-9]' then
    raise exception 'Password: at least 8 characters with letters and a number.';
  end if;
  if v_role not in ('student', 'teacher') then raise exception 'Role must be student or teacher.'; end if;
  if v_class not in ('9', '10', '11', '12', 'hvac', 'feynman', 'ielts', 'languages', 'any') then raise exception 'Unknown class.'; end if;
  if v_class = 'any' then v_stream := 'any'; end if;

  insert into auth.users (instance_id, id, aud, role, email, encrypted_password, email_confirmed_at,
    raw_app_meta_data, raw_user_meta_data, created_at, updated_at,
    confirmation_token, recovery_token, email_change_token_new, email_change, email_change_token_current,
    phone_change, phone_change_token, reauthentication_token)
  values ('00000000-0000-0000-0000-000000000000', v_id, 'authenticated', 'authenticated',
    v_email, extensions.crypt(p_password, extensions.gen_salt('bf')), now(),
    '{"provider":"email","providers":["email"]}',
    jsonb_build_object('nickname', v_nick, 'class', v_class, 'stream', v_stream),
    now(), now(), '', '', '', '', '', '', '', '');
  insert into auth.identities (id, user_id, identity_data, provider, provider_id, last_sign_in_at, created_at, updated_at)
  values (gen_random_uuid(), v_id, jsonb_build_object('sub', v_id::text, 'email', v_email, 'email_verified', true),
    'email', v_id::text, now(), now(), now());

  -- handle_new_user (001) made the profile row; approve it with the chosen role and access
  update public.profiles
     set nickname = v_nick, role = v_role, status = 'approved', approved_at = now(),
         class = v_class, stream = v_stream, subjects = coalesce(p_subjects, '{}'), must_change_password = true
   where id = v_id;
  if not found then raise exception 'The profile was not created. Run 001_init.sql and 002_security.sql first.'; end if;
  return v_id;
end $$;
revoke execute on function public.admin_create_user(text, text, text, text, text, text[]) from public, anon;
grant execute on function public.admin_create_user(text, text, text, text, text, text[]) to authenticated;


create or replace function public.group_save(p_id uuid, p_name text, p_class text, p_stream text, p_subject text, p_teacher uuid default null)
returns uuid language plpgsql security definer set search_path = '' as $$
declare v_teacher uuid := coalesce(p_teacher, auth.uid()); v_name text := trim(coalesce(p_name, '')); g public.groups;
        v_class text := coalesce(nullif(p_class, ''), '12');
        v_stream text := coalesce(nullif(p_stream, ''), case when coalesce(nullif(p_class, ''), '12') in ('9','10','hvac','feynman','ielts','languages') then 'general' else 'science' end);
begin
  if not public.is_staff() then raise exception 'Only teachers and the admin can do this.'; end if;
  if not public.is_admin() then v_teacher := auth.uid(); end if;
  if not exists (select 1 from public.profiles p where p.id = v_teacher and p.role in ('teacher', 'admin') and p.status = 'approved') then
    raise exception 'Pick an approved teacher.';
  end if;
  if char_length(v_name) not between 1 and 60 then raise exception 'Group name: 1–60 characters.'; end if;
  if v_class not in ('9', '10', '11', '12', 'hvac', 'feynman', 'ielts', 'languages') then raise exception 'Unknown class.'; end if;
  if p_subject is not null and p_subject !~ '^[a-z0-9-]{2,40}$' then raise exception 'Unknown subject.'; end if;
  if p_id is null then
    insert into public.groups (teacher_id, name, class, stream, subject) values (v_teacher, v_name, v_class, v_stream, nullif(p_subject, ''))
    returning id into p_id;
  else
    g := ng_private.my_group(p_id);
    update public.groups set teacher_id = v_teacher, name = v_name, class = v_class, stream = v_stream, subject = nullif(p_subject, '') where id = g.id;
  end if;
  return p_id;
end $$;
revoke execute on function public.group_save(uuid, text, text, text, text, uuid) from public, anon;
grant execute on function public.group_save(uuid, text, text, text, text, uuid) to authenticated;

