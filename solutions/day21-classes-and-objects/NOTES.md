# Day 21 — Classes and objects

**Scheduled:** 21 November 2026

**Upstream material:** `../../21_Day_Classes_and_objects`

## What I did

Level 1: a `Statistics` class wrapping the `ages` list, with `count`,
`sum`, `min`, `max`, `range`, `mean`, `median`, `mode`, `var`, `std`, and
`freq_dist` as methods reading `self.data` instead of taking the list as
a parameter each call. Output matches the lesson's expected values
exactly (mode `{'mode': 26, 'count': 5}`, `freq_dist` in the same
tie-break order, `std`/`var` matching once rounding precision is
accounted for). Level 2: a `PersonAccount` class with `incomes`/
`expenses` as lists of `{amount, description}` dicts, `add_income`/
`add_expense`, `total_income`/`total_expense`/`account_balance`, and a
formatted `account_info()` printout. Correct on the first run.

## What tripped me up

- `freq_dist`'s `return` was indented to the *class* body's level instead
  of the method's — closed the method one line too early and left a bare
  `return` sitting in the class body, which is as illegal there as at
  module level: `SyntaxError: 'return' outside function`.
- Believed `sum`/`min`/`max` **methods** on the class would shadow the
  builtin `sum`/`min`/`max` functions when called unqualified inside
  other methods, and aliased them (`builtins_sum = sum`, etc.) to work
  around it. That's not how Python scoping works — a method is only
  reachable via `self.method()` or `ClassName.method`, it never rebinds
  the bare global name inside other methods' bodies. Proof was in the
  code itself: `mode()` already called plain `min(...)` with no alias
  and worked fine.
- On the retyped class, `std` and `freq_dist` ended up indented to
  `var`'s *body* level (8 spaces) instead of the class body's level (4
  spaces) — and after `var`'s `return`, so they became dead, nested
  function definitions inside `var`, never real methods on `Statistics`
  at all.
- After fixing the class, kept calling methods on `s` — the instance
  created from the *old*, broken class — and got `AttributeError: has no
  attribute 'std'`/`'freq_dist'`. Redefining a class under the same name
  doesn't retroactively change which class an already-existing instance
  belongs to; `s = Statistics(ages)` had to be re-run to get a fresh
  instance of the corrected class.
- Called `s.count` (no parentheses) and got `<bound method ...>` printed
  instead of `25` — same "define vs. call" distinction as every function
  this session, just now via `.` access on an instance.

## Worth remembering

- `__init__` is the one place "define vs. execute" actually becomes a
  feature rather than a trap: each instance's `self.data` is genuinely
  separate from every other instance's, in a way a plain function's
  local variables never persisted between calls.
- Reassigning a class name only affects *future* instantiations — every
  object already created from the old class keeps pointing at that old
  class object, methods and all.
- `var`/`std` here round to 2 decimal places (`17.54`, `4.19`); the
  lesson's expected `17.5`/`4.2` is the exact same number rounded to 1
  decimal instead — not a discrepancy in the math, just display
  precision.
