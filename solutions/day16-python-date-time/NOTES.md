# Day 16 — Python date time

**Scheduled:** 16 November 2026

**Upstream material:** `../../16_Day_Python_date_time`

## What I did

All 6 exercises: pulled day/month/year/hour/minute/second/timestamp from
`datetime.now()`, formatted it with `strftime`, parsed `"5 December,
2019"` back into a `datetime` with `strptime`, computed the time
difference to next New Year's Day and since the Unix epoch (both via plain
`datetime` subtraction, which returns a `timedelta`), and a short
reflection on datetime's real-world uses.

## What tripped me up

- A couple of paste artifacts rather than real bugs: a stray `print(v)`
  typo (self-caught by the REPL's `NameError`), and two `SyntaxError`s
  from extra `}` / `"` characters that leaked into a `print(...)` call
  while copying — fixed by retyping the line cleanly.

## Worth remembering

- `now.timestamp()` and a naive `now - datetime(1970, 1, 1)` subtraction
  only agree numerically when the local UTC offset is exactly zero.
  `.timestamp()` converts a naive local datetime to a POSIX timestamp by
  subtracting the local UTC offset; naive subtraction against a naive
  epoch datetime does no such adjustment. They matched here because the
  UK sits on GMT (UTC+0) from late October to late March — during British
  Summer Time (UTC+1) the two numbers would differ by exactly 3600
  seconds.
- `timedelta.days` and `timedelta.seconds` are separate fields, not a
  combined duration — `seconds` is always the sub-day remainder (0 to
  86399), so getting hours/minutes out of it needs `seconds // 3600` and
  `(seconds // 60) % 60` rather than treating `seconds` as a running
  total.
- `strptime`'s format string mirrors `strftime`'s — `"%d %B, %Y"` both
  parses and would print a date in "5 December, 2019" shape; the two
  methods are inverses of each other using the same format codes.
