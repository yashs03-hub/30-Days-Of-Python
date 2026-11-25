# Day 25 — Pandas

**Scheduled:** 25 November 2026

**Upstream material:** `../../25_Day_Pandas`

## What I did

Worked the 5 exercises against the real `data/hacker_news.csv` (20,099 rows)
as 7 functions in `exercises.py`: read, head/tail, title as a Series, shape,
filter titles by substring (python / JavaScript), and a proper exploration
pass (dtypes, nulls, key uniqueness, skew, top authors, year-over-year via
groupby).

## What tripped me up

Nothing broke. The one real catch was in the filtering itself: `str.contains`
is case-sensitive by default, so a plain `"JavaScript"` filter undercounted
by one row (a title with lowercase "javascript" slipped through until
`.str.lower()` was added first).

## Worth remembering

- pandas 3.0 default string columns now report `dtype: str`, not the old
  `object` catch-all this course (written years before pandas 3.0) still
  assumes everywhere — if a later day's snippet checks `df.dtypes == object`
  it won't match string columns anymore.
- `df.shape` answers "how many rows and columns" in one call — `(rows, cols)`
  — no need for `len(df)` + `len(df.columns)` separately.
- Skew check: num_points mean (50.3) >> median (9) — a handful of
  very-high-point posts are dragging the mean up, most posts sit low.
- `cmts.idxmax()` gives the *index* of the max, not the max value itself —
  useful for pulling the whole row (title) behind a stat, not just the number.
- `exercises.py` hardcodes the CSV as an absolute path under this machine's
  home dir — fine for now, but would break if this repo is ever cloned
  somewhere else. A relative path from the file's own location would travel
  better.

