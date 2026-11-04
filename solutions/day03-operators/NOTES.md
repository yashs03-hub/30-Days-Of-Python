# Day 3 — Operators

**Scheduled:** 3 November 2026

**Upstream material:** `../../03_Day_Operators`

## What I did

Comparison/logical operators, casting with `int()`/`float()`, five `input()`-driven
scripts (triangle area & perimeter, rectangle, circle, pay, seconds-lived), slope/
intercept/distance calculations, and a batch of type/truthiness checks (18/19/20).
Exercise 23 (the power table) deferred — needs loops, covered Day 10.

## What tripped me up

- Typing a REPL's *own prompt output* back in as if it were code, twice: once after
  `input()` was already waiting (typed the next statement as the answer, got
  `ValueError`), once pasting `Enter base: 5` verbatim into a new command
  (`SyntaxError: invalid syntax`). The prompt text Python prints is not something you
  retype — you only type the value after it.
- Pasting indented top-level statements (no preceding `:`-block) → `IndentationError`,
  same root cause as Day 2's paste issue.
- `int('9.8')` raises `ValueError` — `int()` can't parse a string with a decimal point.
  The fix is `int(float('9.8'))`, converting through `float` first.
- Exercise 15 in the course material asserts "there is no 'on' in both dragon and
  python" — that's actually false (`'on' in 'dragon'` and `'on' in 'python'` are both
  `True`). Trusted the actual runtime result over the written claim.

## Worth remembering

- `==` compares *value*; `is` compares *object identity*. `2 == 2.0` is `True` even
  though one's an `int` and the other's a `float`.
- `input()` always returns a `str` — cast immediately with `int()`/`float()` before
  doing arithmetic on it.
- f-strings (`f'{var}'`) are Day 4 material, picked up a day early — cleaner than
  comma-separating pieces in `print()`.

