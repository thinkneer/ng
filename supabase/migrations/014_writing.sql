-- 014: a private writing space for the admin (admin decision, 13 Dec 2026).
-- The admin writes his own book on the phone (route #/write). Everything he writes lives ONLY in these two tables:
-- never in the repo (it is public) and never in a file on the site.
--   writing_books  : one row per book (title, premise, ending, word goal, a small daily word log)
--   writing_pieces : chapters, story-bible entries (characters, places, world rules, history, themes) and quick ideas
-- Who can read or write a row: its owner, and only while the owner is the admin. Nobody else, not even through the
-- members view. Rows are soft-deleted (deleted = true) so a phone that was offline can sync its deletes later.
-- Run after 013 in the Supabase SQL editor. Safe to run again.

create table if not exists public.writing_books (
  id          uuid primary key,
  owner_id    uuid not null default auth.uid() references public.profiles(id) on delete cascade,
  title       text not null default 'Untitled' check (char_length(title) <= 160),
  subtitle    text not null default '' check (char_length(subtitle) <= 240),
  premise     text not null default '' check (char_length(premise) <= 4000),
  ending      text not null default '' check (char_length(ending) <= 8000),
  goal_words  int  not null default 60000 check (goal_words between 1000 and 1000000),
  daily_words int  not null default 400 check (daily_words between 50 and 20000),
  log         jsonb not null default '{}'::jsonb,
  deleted     boolean not null default false,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

create table if not exists public.writing_pieces (
  id         uuid primary key,
  book_id    uuid not null references public.writing_books(id) on delete cascade,
  owner_id   uuid not null default auth.uid() references public.profiles(id) on delete cascade,
  kind       text not null check (kind in ('chapter', 'bible', 'idea')),
  category   text not null default '' check (char_length(category) <= 40),   -- bible: character | place | rule | history | theme | other
  part       text not null default '' check (char_length(part) <= 120),      -- chapter: the act or part it belongs to
  parent     uuid,                                                           -- idea: the chapter or bible entry it was filed into
  title      text not null default '' check (char_length(title) <= 300),
  plan       text not null default '' check (char_length(plan) <= 20000),    -- chapter: what happens and why; bible: one line
  body       text not null default '' check (char_length(body) <= 400000),
  status     text not null default 'idea' check (status in ('idea', 'outline', 'draft', 'revised', 'done')),
  position   double precision not null default 0,
  deleted    boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists writing_pieces_book on public.writing_pieces (book_id);

alter table public.writing_books  enable row level security;
alter table public.writing_pieces enable row level security;

-- Owner only, and only the admin may own writing. No one else can see that these rows exist.
drop policy if exists "writing_books: owner" on public.writing_books;
create policy "writing_books: owner" on public.writing_books for all
  using (owner_id = auth.uid() and public.is_admin())
  with check (owner_id = auth.uid() and public.is_admin());
drop policy if exists "writing_pieces: owner" on public.writing_pieces;
create policy "writing_pieces: owner" on public.writing_pieces for all
  using (owner_id = auth.uid() and public.is_admin())
  with check (owner_id = auth.uid() and public.is_admin()
              and exists (select 1 from public.writing_books b where b.id = book_id and b.owner_id = auth.uid()));

revoke all on public.writing_books, public.writing_pieces from anon;
grant select, insert, update, delete on public.writing_books, public.writing_pieces to authenticated;
