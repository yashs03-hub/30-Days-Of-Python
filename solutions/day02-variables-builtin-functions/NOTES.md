# Day 2 — Variables & builtin functions

**Scheduled:** 2 November 2026

**Upstream material:** `../../02_Day_Variables_builtin_functions`

## What I did

Declared variables individually and on one line, ran the seven arithmetic
operators into named variables, computed circle area/circumference with
`math.pi`, checked `type()` on several variables, and collected four values
with `input()`. Worked live in the shell, then transcribed into
[`exercises.py`](exercises.py).

## What tripped me up

- `import.math` (dot instead of space) → `SyntaxError: invalid syntax`.
- Multi-line paste into the REPL (`num_one = 5` followed by indented
  continuation lines) raised `IndentationError: unexpected indent` twice
  before pasting it as a single unindented block worked.
- `country = England` (no quotes) → `NameError`, same lesson as Day 1.
- Mixed up which formula goes with which circle measurement: first wrote
  `circum_of_circle = math.pi * math.pi ** 2` (used `math.pi` twice, never
  `radius`), then `math.pi * radius ** 2` (that's the *area* formula) before
  landing on the actual circumference formula, `math.pi * radius * 2`. The
  tell was noticing `circum_of_circle` kept coming out identical to
  `area_of_circle`.
- `age = input(...)` is always a **string**, even though `age = 24` (typed
  directly) is an `int` — `input()` never returns anything but `str`.
- Called `help(keywords)` (no quotes) → `NameError: name 'keywords' is not
  defined`; needs to be the string `help('keywords')`.

## Worth remembering

- One `=` sign is the tell for real multi-assignment (`a, b, c = 1, 2, 3`);
  three separate `=` lines is just three ordinary assignments, not the same
  thing.
- `type(variable)` checks the variable's current value; `type('literal')`
  checks something else entirely, even if they currently hold the same value.
- `math.pi` — dot notation reaches into a module's namespace; same mechanism
  as calling a method on a string or list later in the course.

