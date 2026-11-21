# Day 20 — PIP / Python package manager

**Scheduled:** 20 November 2026

**Upstream material:** `../../20_Day_Python_package_manager`

## What I did

`requests` and `bs4` were already installed, so no `pip install` needed.
Exercise 1: ten most frequent words in Romeo and Juliet fetched from
Project Gutenberg via `requests`, with a graceful fallback to the local
`data/romeo_and_juliet.txt` file when the live request fails. Exercise 3:
ten largest countries by area, ten most spoken languages, and the total
count of distinct languages, from `restcountries.com/v3.1/all` with a
fallback to `data/countries_data_long.json`. Exercise 4: scraped dataset
titles from UCI's datasets page with `requests` + `BeautifulSoup`.
Exercise 2 (cats API stats) was skipped — see below.

## What tripped me up

- **Exercise 3 formatting**: `f"{value:,12.0f}"` raised `ValueError:
  Invalid format specifier` — the format mini-language requires
  `[width][,][.precision][type]` in that order; the comma (thousands
  separator) has to come *after* the width, not before it. Fixed to
  `{value:12,.0f}`.
- **Exercise 4**: a bare `try:` with no `except`/`finally` at all —
  `SyntaxError: expected 'except' or 'finally' block`. A `try` can't
  exist on its own in Python; it always needs at least one `except` or a
  `finally`. Because the statement failed to parse, nothing inside it
  (including `datasets`) was ever created, so the next line hit
  `NameError` for an unrelated-looking reason.

## Dependencies on live data, now stale by nature

- **Gutenberg** (`gutenberg.org`) was returning `503` for the entire
  domain, not just this file, when tested — handled with a `try`/`except`
  falling back to the local speech-era file from Day 19.
- **Cats API** (`api.thecatapi.com/v1/breeds`) now returns `403
  Authentication required` — it started requiring a free API key after
  this lesson was written. Skipped rather than signing up for a key.
- **RestCountries v3.1** (`restcountries.com/v3.1/all`) is now fully
  deprecated — it returns `{"success": false, "data": null, "errors":
  [...]}` instead of a country list. Caught via an explicit
  `isinstance(payload, list)` check that raises if the shape is wrong,
  then falls back to `data/countries_data_long.json`. That file's
  language/area counts differ slightly from `countries_data.json`'s (e.g.
  Portuguese 10 vs. 9) because it's a different, apparently more complete
  dataset — not a bug, just a different source.
- **UCI's dataset listing** (`archive.ics.uci.edu/datasets`) is now a
  client-rendered SvelteKit app (its asset paths are a giveaway —
  `_app/immutable/...`). The full 600+ dataset catalog loads via
  JavaScript/API calls after the page loads; static `requests` +
  `BeautifulSoup` can only ever see the handful of links baked into the
  initial server-rendered HTML — 10 in this case. The lesson's own
  walkthrough targets the *old* UCI site (`/ml/datasets.php`, a
  `cellpadding='3'` HTML table), which no longer reflects the current
  site's structure. Treated "10 datasets, everything reachable via
  static scraping" as the honest, complete answer rather than chasing a
  JS-rendering workaround.

## Worth remembering

- A `SyntaxError` during a multi-line paste discards the whole
  statement — same lesson as Day 19's missing-comma bug, now seen with a
  bare `try`.
- When falling back from a live API to a local file on exception, make
  sure anything that *uses* the live-only variable afterward (here,
  `soup`) can't end up undefined — guard with `if soup else []` rather
  than assuming the `try` branch always ran.
- Checking a live site's actual response shape (`curl` the URL, inspect
  the JSON/HTML) before writing scraping code would have caught two of
  this day's three API surprises earlier — API/website churn is a real,
  recurring cost of this kind of exercise, not a one-off.
