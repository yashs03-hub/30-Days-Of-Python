# Day 24 — Statistics

**Scheduled:** 24 November 2026

**Upstream material:** `../../24_Day_Statistics`

## What I did

Worked through the NumPy tour as 8 standalone functions in `exercises.py`
(array creation, inspection, vectorized math, 2D indexing/slicing, array
construction helpers, stats functions, random numbers) instead of copy-pasting
the markdown snippets verbatim — each prints its own before/after so the point
of each section is visible in the output, not just in the code.

## What tripped me up

Nothing this time — pasted the whole thing into the REPL again (same as
Day 23) but kept blank lines only at the natural end of each `def`, never mid-
block, so none of yesterday's premature-block-closing happened.

## Worth remembering

- Summing 1M floats: NumPy's vectorized `.sum()` was ~45x faster than a plain
  Python `for` loop — because it runs as one compiled C loop over contiguous
  memory instead of interpreter bytecode per element.
- `np.nan` poisons any aggregate it touches (`np.mean` on an array with one
  `nan` returns `nan`) — use `np.nanmean`/`np.nanstd` etc. when real data has
  missing values.
- Axis semantics: the axis number names the dimension that *collapses*.
  `axis=0` collapses rows → one result per column; `axis=1` collapses
  columns → one result per row.
- `np.random.seed(42)` pins the whole random stream, not just the next call —
  makes the rest of the script's random output reproducible.

