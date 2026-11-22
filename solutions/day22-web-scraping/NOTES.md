# Day 22 — Web scraping

**Scheduled:** 22 November 2026

**Upstream material:** `../../22_Day_Web_scraping`

## What I did

Exercise 1: scraped BU's facts/stats page (`bu.edu/president/boston-
university-facts-stats/`) into `bu_stats.json` — 8 stats, each with its
numeric value, optional `$` prefix / `+` suffix, and label. Exercise 3:
scraped the US presidents table from Wikipedia into `us_presidents.json`
— 47 numbered presidencies (Grover Cleveland and Donald Trump each
counted twice, for their non-consecutive terms, matching the official
numbering), with name, birth/death years, term dates, party, elections
won, and vice presidents. Both ran correctly on the first attempt.
Exercise 2 (UCI dataset table) was skipped.

## What tripped me up

- Nothing — both exercises were correct first try. The real difficulty
  was structural rather than buggy: BU's stats aren't in an HTML
  `<table>` at all (they're `div.bu-stat-element` blocks with nested
  prefix/suffix spans), and Wikipedia's presidents table has genuinely
  messy `colspan`/`rowspan` structure (multiple VP-change rows merged
  into a single president's term, Cleveland's and Trump's two
  non-consecutive terms as separate rows).

## Dependencies on live data, now stale by nature

- **Exercise 2** (UCI dataset table): the lesson's URL
  (`archive.ics.uci.edu/ml/datasets.php`) now redirects straight to the
  same client-rendered SvelteKit app hit on Day 20's exercise 4 — the
  full catalog loads via JS/API calls after page load, so static
  `requests` + `BeautifulSoup` can't reach it. Same conclusion, not
  re-litigated.

## Worth remembering

- Not every "scrape this page" exercise means find a `<table>` — BU's
  stats page uses a stack of styled `<div>`s with meaningful CSS classes
  (`bu-stat-has-prefix-dollar`, `bu-stat-has-suffix-plus`) instead. The
  classes themselves double as a built-in correctness check: asserting
  `('bu-stat-has-prefix-dollar' in classes) == (prefix == '$')` would
  immediately flag it if the page's markup and the parsing logic ever
  disagreed.
- Wikipedia's `colspan`/`rowspan` tables are genuinely irregular —
  building a `(row, col) -> text` grid first (expanding each cell across
  every row/col it spans) and then reading fixed-width rows out of that
  grid handles it far more robustly than assuming one `<tr>` always maps
  to one table row of data.
- A row with a blank "No." column isn't a new president — it's a
  continuation row for the president directly above (e.g. a VP died and
  was replaced mid-term). Detecting "blank first cell → merge into the
  previous record" rather than "blank first cell → new record with
  missing data" is what made Madison's and FDR's multi-VP terms come out
  correct.
- `for` loop variables keep their last value after the loop ends — handy
  for a quick post-loop spot check (`p['party']` after `for p in
  presidents: ...`) without re-indexing into the list.
