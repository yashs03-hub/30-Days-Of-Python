# Day 19 — File handling

**Scheduled:** 19 November 2026

**Upstream material:** `../../19_Day_File_handling`

## What I did

All of Level 1 and Level 2. Level 1: line/word counts across the four
speeches, `most_spoken_languages`/`most_populated_countries` reading
`data/countries_data.json` via `json.load()` (matching Day 11/14's
results on the same dataset). Level 2: incoming-email extraction from
`data/email_exchanges_big.txt`, a reusable `find_most_common_words`
applied to all four speeches and to `romeo_and_juliet.txt`, a Jaccard
text-similarity check between Michelle's and Melina's speeches using
`data/stop_words.py`, and Hacker News line counts for
Python/JavaScript/Java-but-not-JavaScript.

## What tripped me up

- `most_spoken_languages`: the tally dict, nested `for` loops, and
  `return` were typed at column 0 instead of inside the function body —
  same "function closes early" mistake as Day 14/18, just applied to a
  fresh function. Fixed by keeping every line of the function body at one
  consistent indentation from `def` through `return`.
- `most_populated_countries`: a missing comma after the first argument to
  `sorted()` (`countries_data` immediately followed by `key=...` on the
  next line with no comma) caused `SyntaxError: invalid syntax. Perhaps
  you forgot a comma?` — and because the whole `def` statement failed to
  parse, the function was never created at all, which is why the very
  next call raised `NameError`, not some scope issue.
- `find_most_common_words`: an `else:` was indented to match the `with`
  statement nested inside the `if`, rather than the `if` itself — `with`
  has no `else` clause (only `if`/`for`/`while`/`try` do), so Python
  couldn't attach it anywhere. Had to dedent `else:` to the `if`'s own
  level, and also pull the rest of the function body back from column 0
  to the function's indentation (the same mistake as above, stacked on
  top of the first one).

## Worth remembering

- A `SyntaxError` during a multi-line paste discards the *entire*
  statement — nothing partially defines. If a `def` fails to parse, the
  function doesn't exist at all afterward, which is why the resulting
  error on the next line is a plain `NameError`, not a scope subtlety.
- `\b[A-Za-z]+\b` splits contractions at the apostrophe — `he's` becomes
  two separate words, `he` and `s`. That's why Michelle's speech's top-10
  included a lone `'s'` entry; not a bug, just something to expect from a
  letters-only word pattern on real prose.
- `\bjava\b` already excludes matches inside `javascript` on its own —
  there's no word boundary between "java" and "script" in that string —
  so the extra `and not re.search(r"javascript", ...)` guard is
  redundant, though harmless.
- `exec()` for `stop_words.py` (an assignment statement) vs. `eval()` for
  `countries_data.json`/`countries-data.py`-style bare literals — same
  distinction established back on Day 11/14, applied again here.
