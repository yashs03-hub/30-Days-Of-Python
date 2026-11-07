# Day 7 — Sets

**Scheduled:** 7 November 2026

**Upstream material:** `../../07_Day_Sets`

## What I did

All 5 Level 1 exercises (length, `.add()`, `.update()` with multiple items,
`.remove()`, proving `.discard()` is silent on a missing item), all 7 Level 2
exercises (union, intersection, `issubset`, `isdisjoint`, union commutativity,
symmetric difference, deleting both sets), and all 3 Level 3 exercises
(list-vs-set length comparison, a 4-way string/list/tuple/set comparison, and
counting unique words in a sentence via `.split()` + `set()`).

## What tripped me up

- The usual "explanation typed as bare code instead of a quoted string" error
  (`print(List is bigger because ...)` → `SyntaxError`), twice in a row before
  landing on wrapping the whole sentence in quotes.
- Another stray leading-space `IndentationError` from retyping a line after an
  error — now a well-established pattern across most days this week.
- Exercise 5 (remove vs discard) only got proven one-sided: showed
  `.discard()` silently doing nothing on a missing item, but didn't actually
  trigger `.remove()`'s `KeyError` on the same case to see the contrast
  directly. The stated explanation is correct per the lesson material, just
  not independently confirmed by running it.

## Worth remembering

- Sets are unordered — printed/iterated order is not guaranteed and can
  differ between runs (even on the same data), unlike lists/tuples which
  preserve insertion order. Don't rely on set order for anything.
- `.discard()` is the "safe" removal (no error if missing); `.remove()` is the
  "loud" one (`KeyError` if missing) — pick based on whether a missing item is
  expected or should be treated as a bug.
- `set()` collapsing duplicates is the fast way to answer "how many unique
  X are there" for any collection — convert, then `len()`.
- Across string/list/tuple/set: ordered+immutable (string, tuple) vs
  ordered+mutable (list) vs unordered+mutable+unique-only (set) — four
  distinct trade-offs between order, mutability, and duplicate-handling.
