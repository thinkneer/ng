-- 016: my articles (admin request, 22 Dec 2026). The admin pastes a link to an article (#/articles); the 4-hourly run
-- reads it and writes our own full notes on it. Adding a link also fetches the page once, keeps only the article's words
-- (headline, writer, date, text) in the admin's own row, and the reader opens it from there.
-- The repo is public, so nothing about an article ever goes into it: the link, the admin's note and our notes live ONLY
-- in this table. Who sees them: the admin alone. The run comes in with the run key of 015, through the functions below.
-- The saved text is one person's private reading copy: nobody else can open it and nothing publishes it.
-- Run after 015 in the Supabase SQL editor. Safe to run again, also over the first version of this file.

create table if not exists public.articles (
  id         uuid primary key default gen_random_uuid(),
  url        text not null check (url ~* '^https?://[^[:space:]]+$' and char_length(url) <= 2000),
  title      text not null default '' check (char_length(title) <= 300),
  note       text not null default '' check (char_length(note) <= 500),      -- what the admin wants from it (optional)
  status     text not null default 'open' check (status in ('open', 'done', 'failed')),
  site       text not null default '' check (char_length(site) <= 120),
  author     text not null default '' check (char_length(author) <= 200),
  published  text not null default '' check (char_length(published) <= 60),
  body       text not null default '' check (char_length(body) <= 200000),   -- our own notes (Markdown)
  result     text not null default '' check (char_length(result) <= 300),    -- the run's one line, e.g. why it could not be read
  created_by uuid references public.profiles(id) on delete set null default auth.uid(),
  created_at timestamptz not null default now(),
  done_at    timestamptz
);
-- the cleaned article: { title, author, site, published, blocks: [{ k, t }], from: 'site' | 'paste', saved_at }
alter table public.articles add column if not exists page jsonb check (page is null or octet_length(page::text) <= 1000000);
alter table public.articles add column if not exists saved boolean generated always as (page is not null) stored;
create unique index if not exists articles_url on public.articles (md5(url));
create index if not exists articles_open on public.articles (status, created_at);
alter table public.articles enable row level security;
drop policy if exists "articles: admin" on public.articles;
create policy "articles: admin" on public.articles for all using (public.is_admin()) with check (public.is_admin());
revoke all on public.articles from anon;
grant select, insert, update, delete on public.articles to authenticated;

-- The links waiting for notes, oldest first (for the scheduled run).
create or replace function public.articles_for_run(p_key text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', a.id, 'kind', 'article', 'url', a.url, 'title', a.title,
      'note', a.note, 'page', a.page, 'created_at', a.created_at) order by a.created_at)
    from public.articles a where a.status = 'open'), '[]'::jsonb);
end $$;
revoke execute on function public.articles_for_run(text) from public;
grant execute on function public.articles_for_run(text) to anon, authenticated;

-- Save the notes on one open article, or (no body) say why it could not be read.
create or replace function public.article_save_by_run(p_key text, p_id uuid, p_article jsonb) returns boolean
language plpgsql security definer set search_path = '' as $$
declare txt text := coalesce(p_article->>'body', '');
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  update public.articles set
      title     = left(coalesce(nullif(p_article->>'title', ''), title), 300),
      site      = left(coalesce(p_article->>'site', site), 120),
      author    = left(coalesce(p_article->>'author', author), 200),
      published = left(coalesce(p_article->>'published', published), 60),
      result    = left(coalesce(p_article->>'result', ''), 300),
      body      = case when txt <> '' then txt else body end,
      status    = case when txt <> '' then 'done' else 'failed' end,
      done_at   = now()
    where id = p_id and status = 'open';
  return found;
end $$;
revoke execute on function public.article_save_by_run(text, uuid, jsonb) from public;
grant execute on function public.article_save_by_run(text, uuid, jsonb) to anon, authenticated;

-- Fetching a page: a browser may not fetch another site's page, so the database asks for it and hands it straight to the
-- admin's phone, which picks out the text (app/article-live.js) and saves only that. It goes as an ordinary unsigned visitor
-- with an honest name: a site that refuses it, or a paid article, is read on its own site instead.
do $$ begin
  create extension if not exists http with schema extensions;
exception when others then raise notice 'The http extension is not available (%). Links, notes and pasted text still work; fetching a page will not.', sqlerrm;
end $$;

-- the fetch itself: called only by the two functions below, by nobody directly
create or replace function public.article_fetch(p_url text) returns jsonb
language plpgsql security definer set search_path = extensions, pg_temp as $$
declare r record; host text := lower(substring(p_url from '^https://([^/?#]+)'));
begin
  -- https pages on a named public host only: no logins, ports, bare numbers or inside names
  if host is null or host !~ '^([a-z0-9-]+\.)+[a-z]{2,}$' or host ~ '\.(local|internal|localhost)$' then
    raise exception 'Only an https link to a public website can be opened.';
  end if;
  perform http_set_curlopt('CURLOPT_TIMEOUT_MS', '7000');
  perform http_set_curlopt('CURLOPT_USERAGENT', 'Mozilla/5.0 (compatible; ng-reader/1.0)');
  select status, content_type, content into r from http_get(p_url);
  if coalesce(r.content_type, '') !~* 'html' then return jsonb_build_object('status', r.status, 'html', ''); end if;
  return jsonb_build_object('status', r.status, 'html', left(r.content, 3000000));
end $$;
revoke execute on function public.article_fetch(text) from public, anon, authenticated;

create or replace function public.article_page(p_url text) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Admins only.'; end if;
  return public.article_fetch(p_url);
end $$;
revoke execute on function public.article_page(text) from public, anon;
grant execute on function public.article_page(text) to authenticated;

-- The run's quality check (Niyaz, 22 Dec 2026: "compare fetched page vs what you could read and keep updating code"):
-- the raw page of a link already in the list (never any other address), and a better cleaned copy after a fix.
create or replace function public.article_html_for_run(p_key text, p_id uuid) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u text;
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  select a.url into u from public.articles a where a.id = p_id;
  if u is null then raise exception 'No such article.'; end if;
  return public.article_fetch(u);
end $$;
revoke execute on function public.article_html_for_run(text, uuid) from public;
grant execute on function public.article_html_for_run(text, uuid) to anon, authenticated;

create or replace function public.article_resave_by_run(p_key text, p_id uuid, p_page jsonb) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.run_key_ok(p_key) then raise exception 'Wrong run key.'; end if;
  if jsonb_typeof(p_page->'blocks') is distinct from 'array' then raise exception 'Not a cleaned article.'; end if;
  update public.articles set page = p_page where id = p_id and coalesce(page->>'from', '') <> 'paste'; -- his own paste is never replaced
  return found;
end $$;
revoke execute on function public.article_resave_by_run(text, uuid, jsonb) from public;
grant execute on function public.article_resave_by_run(text, uuid, jsonb) to anon, authenticated;

notify pgrst, 'reload schema';
