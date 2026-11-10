# Day 9 — Conditionals

**Scheduled:** 9 November 2026

**Upstream material:** `../../09_Day_Conditionals`

## What I did

All 3 Level 1 exercises (driving-age check, comparing two ages with
singular/plural handling via a ternary, comparing two numbers), all 3 Level 2
exercises (score grading A-F, month-to-season lookup with input
normalisation, add-fruit-if-missing), and all 4 Level 3 exercises on the
`person` dict (middle skill, Python-skill membership check, developer-title
logic distinguishing exact-match vs subset-of skill sets, married+country
compound condition).

## What tripped me up

- Twice hit `SyntaxError: invalid syntax` pointing at an `else:`/`elif... else:`
  line that was indented one level too deep — lined up with the `print(...)`
  inside the block above it, instead of with the `if`/`elif` it actually
  belongs to. `else` is a continuation of its matching `if`, not a new
  statement nested inside the block the `if` just opened.
- A related REPL-only gotcha: once an `if` block is typed and a blank line
  lets the REPL execute it, you can't go back and tack an `else` onto it as a
  fresh entry — `SyntaxError: invalid syntax` on a lone `else:`. The whole
  `if`/`elif`/`else` chain has to be typed as one continuous block with no
  blank line until it's fully written.
- The grading exercise's F-range `elif` started as `50 <= score <= 59`
  (should be `0 <= score <= 59` per spec) — missed scores in the true
  bottom range, which fell through to the "Invalid" `else` instead of
  `Grade: F`. Separately hit a false alarm after fixing the range: an earlier
  test run's "Invalid" result had actually come from stale `score` state
  (the chain was run before `score` was reassigned), not the range itself —
  confirmed by checking `print(score)` before rerunning.

## Worth remembering

- `elif` is checked top-to-bottom; the first true branch wins and the rest
  are skipped, even if a later condition would also be true — this is what
  let the grading and skills-title logic rely on branch order rather than
  exhaustive mutual-exclusion checks.
- `==` for "only X and Y" (exact match) vs `.issubset()` for "has X, Y, Z"
  (containment) are genuinely different checks — picking the wrong one
  silently changes what counts as a match.
- The ternary (`'year' if diff == 1 else 'years'`) is a clean one-line
  alternative to a nested `if` purely for picking between two short values.

