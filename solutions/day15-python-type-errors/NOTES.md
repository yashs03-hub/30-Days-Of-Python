# Day 15 — Python type errors

**Scheduled:** 15 November 2026

**Upstream material:** `../../15_Day_Python_type_errors`

## What I did

The single exercise: reproduce all 10 error types from the lesson
(`SyntaxError`, `NameError`, `IndexError`, `ModuleNotFoundError`,
`AttributeError`, `KeyError`, `TypeError`, `ImportError`, `ValueError`,
`ZeroDivisionError`), then fix each. Went a step further than the lesson's
plain broken→fixed REPL transcripts by wrapping each one in a
`try`/`except` that catches and prints the error message, then a separate
fix statement.

## What tripped me up

- `ModuleNotFoundError`'s fix hit `IndentationError: unindent does not
  match any outer indentation level` twice — `import math` and the
  following `print(...)` were indented 1 space, which doesn't match either
  the `except` block's 4-space body or the top-level 0 spaces. Third
  attempt dedented both lines cleanly to column 0 and it worked. Same
  family of bug as Day 14's `get_top_languages` snags — Python's
  indentation rules require a dedent to land exactly on a previously-seen
  level, not just "less than before."

## Worth remembering

- Genuinely invalid syntax typed directly can't be caught by `try`/`except`
  — it fails at parse time, before any execution (and any `try`) starts.
  Wrapping the broken code as a string and running it through `exec()`
  defers parsing to runtime, which is what made the `SyntaxError` example
  catchable at all here.
- `str.rstrip(chars)` strips trailing characters that appear in `chars`
  (any of them, not a literal substring) — used to turn `"12a"` into
  `"12"` before calling `int()`, instead of just reporting the
  `ValueError` and stopping like the lesson's example does.
- A ternary expression (`x if cond else y`) is a clean way to replace a
  `ZeroDivisionError`-prone division with a guarded fallback value in one
  line.
