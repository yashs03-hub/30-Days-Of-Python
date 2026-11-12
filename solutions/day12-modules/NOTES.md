# Day 12 — Modules

**Scheduled:** 12 November 2026

**Upstream material:** `../../12_Day_Modules`

## What I did

All 8 exercises across three levels, no stumbles this time: `random_user_id`
and `user_id_gen_by_user` (6-char alphanumeric IDs via `random.choices`),
`rgb_color_gen` (exact `rgb(r,g,b)` format match), `list_of_hexa_colors` and
`list_of_rgb_colors` (the latter nicely reusing `rgb_color_gen` rather than
duplicating the random logic), `generate_colors` (dispatches between hexa/rgb
modes with a sensible error on anything else), `shuffle_list` (copies before
shuffling, non-mutating), and `seven_random_unique_numbers` (via
`random.sample`, which guarantees no repeats — unlike `random.choices`).

## What tripped me up

- Nothing new — first day without a fresh bug. Mostly reused patterns from
  earlier days (copy-before-mutate, list comprehensions, mode-dispatch via
  if/elif/else) applied to the `random` module's functions.

## Worth remembering

- `random.choices(pop, k=n)` samples *with* replacement (repeats allowed) —
  right for building a random ID or color where repeated characters/digits
  are fine. `random.sample(pop, k=n)` samples *without* replacement —
  needed when the exercise explicitly requires uniqueness (the 7 numbers).
- `random.shuffle(lst)` shuffles **in place** and returns `None` — same
  "mutates, doesn't return" trap as list methods from Day 6. Shuffling a copy
  (`random.shuffle(list(lst))`... carefully, assign the copy to a variable
  first) is what keeps the original list untouched.
- Reusing an already-correct function (`rgb_color_gen`) inside a new one
  (`list_of_rgb_colors`) instead of re-deriving the same random logic is
  exactly what functions are for — Day 11's whole point, applied here.

