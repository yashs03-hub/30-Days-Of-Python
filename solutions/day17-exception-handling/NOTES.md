# Day 17 — Exception handling

**Scheduled:** 17 November 2026

**Upstream material:** `../../17_Day_Exception_handling`

## What I did

The single official exercise: unpack `names` (7 countries) into
`nordic_countries` (first 5, as a list) and `es`/`ru` (last 2,
individually), in one line.

## What tripped me up

- Nothing — correct on the first attempt.

## Worth remembering

- The `*` can go on either side of an unpacking assignment, not just in
  the middle: `*nordic_countries, es, ru = names` puts it first, so
  Python greedily absorbs everything except the last two named targets
  into the starred variable. Day 13/14's `fin, sw, nor, *rest = countries`
  put the star last instead — same mechanism, just choosing which end
  stays fixed.
- The lesson's heavier material (`try`/`except`/`else`/`finally`,
  `*args`/`**kwargs` packing, spreading, `enumerate`, `zip`) wasn't
  exercised directly here — the day's only official exercise is the
  unpacking one above. Worth revisiting those constructs as they come up
  naturally in later days rather than treating this file as proof they've
  been practiced.
