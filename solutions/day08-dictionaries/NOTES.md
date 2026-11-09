# Day 8 — Dictionaries

**Scheduled:** 8 November 2026

**Upstream material:** `../../08_Day_Dictionaries`

## What I did

All 11 exercises: empty `dog` dict, populating it key by key, a 9-key
`student` dict, length, checking the type of the `skills` value, appending
two more skills, pulling keys/values/items out as lists, popping one item,
and deleting one of the two dictionaries entirely.

## What tripped me up

- Tried `print(student[skills])` (using the `skills` *variable* — a list — as
  the index) instead of `print(student['skills'])` (the string key) →
  `TypeError: unhashable type: 'list'`. Real rule behind it: dict keys (and
  set members) must be hashable, which requires being immutable — lists can
  change after creation, so Python can't guarantee a stable hash for one and
  blocks it outright at the type level.
- `del_dog` (treated as one identifier) → `NameError`, instead of `del dog`
  (keyword + variable, two separate tokens).
- The familiar stray-indentation `IndentationError` from retyping after an
  error, again — by now a confirmed habit rather than a one-off.

## Worth remembering

- Dict keys must be hashable/immutable (string, number, tuple); values can be
  anything, including another list or dict — nesting is how `person['address']
  ['street']`-style lookups work.
- `dct['key']` raises `KeyError` if missing; `.get('key')` returns `None`
  instead — same loud-vs-silent split as `.remove()`/`.discard()` on sets.
- `.pop('key')` removes *and returns* the value (useful when you need it);
  `del dct['key']` just removes, no return.

