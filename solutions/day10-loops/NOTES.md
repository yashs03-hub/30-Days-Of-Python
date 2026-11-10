# Day 10 — Loops

**Scheduled:** 10 November 2026

**Upstream material:** `../../10_Day_Loops`

## What I did

All 8 Level 1 exercises (0-10 and 10-0 both ways, triangle, 8x8 grid, the
Day-3-deferred multiplication table, list iteration, even/odd filters), both
Level 2 exercises (running sum, split even/odd sums), and all 3 Level 3
exercises/sub-parts (countries containing "land", loop-based list reversal,
and three analyses of `countries-data.py`: unique language count, top 10
most-spoken languages, top 10 most-populated countries).

## What tripped me up

- The 8x8 grid: the row-ending `print()` was indented level with
  `print("#", end=" ")`, inside the *column* loop instead of the *row* loop —
  so a newline fired after every single `#` (64 lines of one `#` each)
  instead of once per row. Fixed by dedenting it one level, out of the inner
  loop and into the outer loop's body.
- The split even/odd sums: first attempt had `else:` aligned with `for`, not
  `if` — making it a **for-else** (runs once, after the whole loop, with
  whichever value the loop variable held last) rather than a per-iteration
  if-else. `sum_odds` ended up `100` — exactly `i`'s final value (`100`) added
  once, not the actual sum of all odd numbers. Fixing the indentation to
  align `else:` with `if:` made the logic correct, but the *next* run still
  came out wrong (`5100`/`2600`) because `sum_evens`/`sum_odds` weren't reset
  to `0` first — the stale totals from the buggy run were still sitting in
  those variables. Reset-then-rerun gave the correct `2550`/`2500`.
- Tried writing `print(for x in y: ...)` — a `for` loop as an *expression*
  inside a function call. Doesn't work for any formatting: `for...in...:` is
  always a statement and needs its own line, with `print(...)` as its body,
  not the other way around.

## Worth remembering

- `for`/`else` (not `if`/`else`) runs its `else` once, after the loop
  finishes normally — a genuinely different construct from a plain `else`,
  and easy to create by accident via a stray indentation level.
- REPL state persists between runs — rerunning a loop with a bug fixed but
  without resetting the accumulator variables first silently stacks new
  results on old ones, not a fresh clean run.
- `dct.get(key, 0) + 1` is the standard pattern for tally/frequency counting
  without checking "does this key exist yet" every time.
- `sorted(iterable, key=lambda x: ..., reverse=True)[:n]` is the general
  shape for "top N by some field" — same pattern for ranking languages by
  count and countries by population, just a different `key`.

