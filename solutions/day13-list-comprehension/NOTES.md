# Day 13 — List comprehension

**Scheduled:** 13 November 2026

**Upstream material:** `../../13_Day_List_comprehension`

> ⚠️ Calendar clash: London, Percivall Pott (05:13 train, 08:30-17:00)

## What I did

All 7 exercises: filtering, flattening a 2D list, a tuple-of-powers table,
flattening+transforming a list of country/city tuples two different ways
(nested list, then list of dicts), concatenating first/last names, and three
lambda functions for slope/y-intercept/solving a linear equation.

## What tripped me up

- Writing a multi-line list comprehension and losing track of bracket
  balance: first attempt left the outer `[` unclosed
  (`SyntaxError: '[' was never closed`), second attempt added an extra `]`
  that closed the comprehension too early, leaving `for sublist in ...`
  dangling as if it were a fresh top-level statement
  (`IndentationError: unexpected indent`). Splitting the comprehension onto
  separate lines makes long expressions readable but makes bracket-counting
  easier to lose track of — worth counting opens vs closes carefully on
  multi-line ones.

## Worth remembering

- `[expr for x in outer for y in x]` is how you flatten *and* transform in
  one pass — the two `for` clauses read left-to-right like nested loops
  (outer loop first, inner loop second), not right-to-left.
- A list comprehension and a dict comprehension differ only in the
  brackets/expression shape (`[...]` with one value vs `{...}` with a
  `key: value` pair) — the iteration machinery underneath is identical.
- `lambda` is for a short, throwaway, single-expression function — anything
  needing multiple statements or a name you'll reuse widely still wants a
  proper `def`.

