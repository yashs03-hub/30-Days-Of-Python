# Day 1 — Introduction

**Scheduled:** 1 November 2026

**Upstream material:** `../../01_Day_Introduction`

## What I did

Worked exercises 1–4 live in the Python shell, then transcribed the working lines into
[`exercises.py`](exercises.py): version check, the 7 operators on `3, 4`, four strings,
and `type()` checks including the list.

## What tripped me up

- `3^4` is bitwise XOR (`7`), not exponentiation — `**` is the only power operator.
- `type(grok)` / `type(Finland)` with no quotes raised `NameError` — bare words are
  variable lookups, not string literals.
- `country = 'England"` (mismatched quote marks) raised `SyntaxError: unterminated
  string literal`.
- A REPL transcript (with `>>>` prompts and printed output mixed in) isn't valid
  Python — a `.py` script needs just the statements, and bare expressions like
  `type(10)` need `print()` since a script doesn't auto-print like the shell does.

## Worth remembering

- `//` floors toward negative infinity; `%` gives the remainder.
- Reading the traceback (`NameError`, `SyntaxError`) tells you exactly what to fix —
  that's the core debugging loop for the rest of this challenge.

