# Day 5 — Lists

**Scheduled:** 5 November 2026

**Upstream material:** `../../05_Day_Lists`

## What I did

All 27 Level 1 exercises (empty list, mixed-type list, the `it_companies`
walkthrough: indexing, modifying, append/insert, join/membership, sort/reverse,
slicing, remove/pop/del/clear/destroy, list concatenation and copy+insert) plus
all 4 Level 2 exercises: stats on the `ages` list (sort, min/max, median,
average, range, abs-difference comparison), finding the middle country and
splitting `countries` in half, and unpacking a 7-item list with `*scandic` to
catch the remainder.

## What tripped me up

- `list("a", "b", "c")` → `TypeError: list expected at most 1 argument, got 3`.
  `list()` isn't a "build me a list from these args" function — it's a
  *converter* that takes one iterable and unpacks it; `[item1, item2, ...]`
  literal syntax is the actual way to build a list from scratch.
- The usual unquoted-name `NameError` (`[humerus, acromion, ...]` instead of
  quoted strings) — same root cause as Day 2's `country = England`.
- A stray leading-space `IndentationError` showed up *again* (now 3+ times
  across Days 2/3/5) specifically when retyping a line after an error rather
  than typing it fresh — a real pattern worth a habit check.
- Day 5's countries-file exercise failed with `FileNotFoundError` because
  Python was launched from `~` instead of the repo root — `exec(open(...))`
  resolves paths relative to wherever the interpreter started, not the
  script's own location.
- Reached for `if`/`else` (Day 9 material) to split an even/odd-length list
  for the "middle item(s)" exercise — good instinct, but hit two syntax snags
  (`else` needs a colon too; REPL blocks need the indentation typed by hand).
  Ended up solving it with pure slicing instead, which works correctly for an
  odd-length list but wouldn't generalise to an even one — noted for later.

## Worth remembering

- List methods mutate **in place** and return `None` — `.append()`,
  `.insert()`, `.remove()`, `.sort()`, `.reverse()`, `.clear()` never return
  the new list, so `lst = lst.append(x)` silently sets `lst` to `None`.
- `.pop()` is the one removal method that *hands back* what it removed —
  useful when you need the value, not just to discard it.
- `del lst[i]` removes an item with no return value; `del lst` destroys the
  variable entirely — different from `.clear()`, which empties the list but
  keeps the (now-empty) variable alive.
- `list1 + list2` builds a *new* list; `.extend()`/`.insert()` modify one of
  the originals — pick based on whether the source lists need to stay intact.
