# Day 4 — Strings

**Scheduled:** 4 November 2026

**Upstream material:** `../../04_Day_Strings`

## What I did

All 34 distinct exercises (36 numbered, #26/#27 are exact duplicates of #23/#25 in
the course material): concatenation, indexing/slicing, acronym-building, the big
string-method tour (`.upper()`, `.replace()`, `.split()`, `.strip()`, `.join()`,
`.startswith()`/`.endswith()`, `.isidentifier()`, etc.), escape sequences, and
string formatting with f-strings.

## What tripped me up

- Minor slips, all self-caught this time without needing a hint: a stray leading
  space before a statement (`IndentationError`), a typo'd `rint(...)` instead of
  `print(...)` (`NameError`), and a missing opening quote on a string literal
  (`SyntaxError: unterminated string literal`).
- Finding the `because because because` slice (#25) needed combining `.find()`
  (first occurrence) with `.rindex()` (last occurrence) + `len('because')` to get
  the correct end boundary — `sentence[start:end]`.

## Worth remembering

- Strings are immutable — every method (`.upper()`, `.replace()`, etc.) returns a
  **new** string; the original is untouched unless you reassign.
- Negative/computed indices avoid hardcoding: `company[len(company) - 1]` instead
  of guessing the last index.
- `30DaysOfPython` fails `.isidentifier()` because it starts with a digit — same
  rule as Day 2's variable-naming constraints, now showing up as a string method.

