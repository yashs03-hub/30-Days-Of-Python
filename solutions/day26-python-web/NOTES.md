# Day 26 — Python web

**Scheduled:** 26 November 2026

**Upstream material:** `../../26_Day_Python_web`

## What I did

Built a 3-route Flask app (home/about/post) in `exercises.py`, with the
`/post` route doing the one piece the course leaves as the real exercise:
a text analyzer that reports word count, character count, and the most
frequent word(s) from submitted text. Used `jinja2.DictLoader` to keep the
four templates (layout/home/about/post) as strings in the same file instead
of a `templates/` folder, with `layout.html` holding the shared nav and
`{% block content %}` for the other three to fill via `{% extends %}`.
Verified with Flask's `test_client()` (GET on all three routes, then POST
to `/post` with a sample sentence) instead of starting a live dev server.

## What tripped me up

Nothing broke. Deliberately used the Day 23 venv
(`solutions/day23-virtual-environment/flask_project/venv`) to run this,
since Flask isn't installed globally — confirmed it's got Flask 3.1.3.

## Worth remembering

- `url_for('home')` in the nav resolves to `/` by *function name*, not by
  hardcoding the path — rename the route's URL later and every link
  pointing through `url_for` still works.
- `Flask.jinja_loader` can be swapped for a `jinja2.DictLoader` to keep
  templates as in-memory strings — handy for a self-contained script, but
  real projects want an actual `templates/` folder so templates get editor
  syntax highlighting and don't bloat `app.py`.
- `app.test_client()` lets you exercise routes (including POST with form
  data) without a running server or a browser — good for exactly this kind
  of "does my logic work" check.
- The text-analyzer logic itself is just `str.split()` + `Counter` from
  `collections` — no new library, just applying Day 7/8 material (sets/dicts)
  to a fresh problem. Had to strip punctuation per-word first or "dog." and
  "dog" would count as different words.

