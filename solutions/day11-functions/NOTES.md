# Day 11 — Functions

**Scheduled:** 11 November 2026

**Upstream material:** `../../11_Day_Functions`

## What I did

All 26 exercises across three levels: 15 Level 1 functions (arithmetic,
temperature conversion, season lookup, slope/quadratic solvers, list
manipulation, ranged sums — several reusing logic from Days 3, 9 and 10, now
wrapped as reusable functions), 6 Level 2 functions (even/odd counting,
factorial, emptiness check, a full stats suite — mean/median/mode/range/
variance/std — default-argument greeting, arbitrary-keyword-argument
printing), and 5 Level 3 functions (primality check, uniqueness check,
same-type check, valid-variable-name check, and the Day-10 language/
population analyses rewritten as reusable functions with default arguments).

## What tripped me up

- `add_all_nums`: the worst bug of the day, and it took three attempts to
  fully fix. First version had `total += num` as dead code after a `return`
  *and* a premature `return total` trapped inside the `for` loop (exiting on
  the very first argument regardless of validity). Fixing the second issue
  without fixing the first left `total` permanently stuck at `0` — a subtle
  state where `add_all_nums(2, 3, 5)` silently returned the wrong answer
  (`0`) while `add_all_nums(2, 'x', 5)` still looked correct (it happened to
  trigger the one working code path, the error branch). Real fix: dedent
  `total += num` to be a sibling of `if`, not nested inside it.
- A genuine "told vs. did" gap: described the final `add_all_nums` fix in
  conversation but hadn't actually re-entered it into the REPL before
  testing — the function that ran was a half-fixed intermediate version, not
  the one actually agreed on. Worth double-checking a described fix was
  really pasted back in before trusting its test output.
- `most_spoken_languages`: referenced `frequency[lang] = ...` without ever
  writing `frequency = {}` first — straightforward `NameError`, fixed by
  adding the missing initialization as the function's first line.
- Several multi-line slice/bracket `SyntaxError`s while splitting
  `sorted(...)[:top_n]` across lines with inconsistent bracket placement.

## Worth remembering

- A function with no `return` implicitly returns `None` — same trap as a
  list method silently returning `None` when its result gets reassigned.
- Default argument values (`def f(data=countries_data):`) are evaluated
  *once*, when the function is defined — not fresh on every call. Fine here
  since `countries_data` doesn't change, but worth knowing as a general
  Python gotcha (it bites hard with *mutable* defaults like `def f(x=[]):`).
- `*args` collects extra positional arguments into a tuple; `**kwargs` does
  the same for keyword arguments into a dict — both let a function accept an
  unknown number of inputs.
- Wrapping Day 3/9/10 logic into named functions (`check_season`,
  `calculate_slope`, `sum_of_numbers`) is the same code, just finally made
  reusable without retyping the body every time it's needed.

