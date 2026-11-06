# Day 6 — Tuples

**Scheduled:** 6 November 2026

**Upstream material:** `../../06_Day_Tuples`

> ⚠️ Calendar clash: Edinburgh, BSSH (05:52 out / 20:57 back)

## What I did

All 5 Level 1 exercises (empty tuple, brothers/sisters tuples, joining them
into `siblings`, length, building `family_members` by prepending `parents`)
and all 7 Level 2 exercises (unpacking `family_members` back into parents and
siblings, joining `fruits`/`vegetables`/`animal_products` into `food_stuff_tp`,
converting it to a list, slicing the middle item and the first/last three,
deleting the tuple, and membership-checking `nordic_countries`).

## What tripped me up

- The real bug of the day: `family_members` was built as `parents + siblings`
  (parents first), but the first unpacking attempt was
  `*unpacked_siblings, father, mother = family_members` — grabbing the *last*
  two items as `father`/`mother`. Since the tuple's last two items are
  actually the sisters, that mislabelled `'Sarah'` as `father` and `'Emily'`
  as `mother`, while the real parents got buried inside `unpacked_siblings`.
  The unpacking *syntax* was fine; it was reaching for the wrong end of the
  tuple relative to how it was actually constructed. Fixed by unpacking from
  the front instead: `father, mother, *unpacked_siblings = family_members`.
- The same stray leading-space `IndentationError` from retyping a line after
  an error, now a confirmed recurring pattern across four-plus days running —
  noted as a typing habit to watch for, not a conceptual gap.

## Worth remembering

- Order matters when building a tuple by concatenation (`a + b` vs `b + a`) —
  it decides which end `*rest` unpacking needs to pull from later. Always
  check the actual order before writing an unpacking line, rather than
  assuming based on how the exercise is phrased.
- Tuples share list's indexing/slicing rules but drop everything that
  mutates — no `.append()`, `.insert()`, `.remove()`, `.sort()`. The only way
  to "change" one is `list(tpl)` → edit → `tuple(lst)` back.
- `del tpl` destroys the whole tuple (and the name binding); there's no way
  to delete a single item from a tuple in place, unlike lists' `del lst[i]`.
