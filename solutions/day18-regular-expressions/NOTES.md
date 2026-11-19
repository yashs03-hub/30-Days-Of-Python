# Day 18 — Regular expressions

**Scheduled:** 18 November 2026

**Upstream material:** `../../18_Day_Regular_expressions`

## What I did

All four exercises across three levels: `most_frequent_words_in_paragraph`
(Level 1 #1), the particle-distance extraction (Level 1 #2),
`is_valid_variable` via regex instead of `str.isidentifier()` (Level 2
#1), and `clean_text` + `most_frequent_words` on a punctuation-mangled
sentence (Level 3 #1). All four outputs matched the lesson's expected
values exactly, including the tie-break order in exercise 1's full
word-frequency list.

## What tripped me up

The same mistake, three separate times in one session — worth naming
properly since it's the actual lesson here, more than any regex syntax:

- **Dead code trapped after `return`, at the function's own indentation
  level.** Demo/test lines (`word_frequencies = fn(...)`, `print(...)`, a
  `for` loop) kept getting typed as the last lines of the function body,
  indented the same as the `return` statement. `return` ends the
  function's execution immediately, so anything after it at that
  indentation never runs — the function itself defines fine (no error),
  but the "test" code silently does nothing.
- Trying to patch that by typing `return sorted(...)` again at the top
  level (column 0, after the function had already closed) hit
  `SyntaxError: 'return' outside function` — unlike a scope or
  indentation slip, this one has no fix via retrying; `return` is simply
  illegal outside a `def`, full stop.
- The actual fix each time: split into three separate top-level blocks —
  define the function (ending cleanly right after `return`), then a
  *new* block for the test list/variable, then a *new* block for the
  call/print/loop. Same shape that worked for Day 17's unpacking and Day
  14's `most_spoken_languages`-adjacent debugging.

## Worth remembering

- `sorted([(count, word) for word, count in counts.items()], reverse=True)`
  sorts tuples lexicographically — first by count, then (for ties) by
  word, descending. That tie-break reproduced the lesson's exact expected
  order, confirming the reference solution uses the same approach.
- `r"-?\d+"` is the fix for extracting signed integers with regex — plain
  `r"\d+"` would split `-12` into a wrongly-stripped `12`.
- `r"^[a-zA-Z_][a-zA-Z0-9_]*$"` is a regex restatement of what
  `str.isidentifier()` already does natively (used back on Day 11) —
  useful practice for regex, but not the tool reached for in regular code.
- `re.sub(r"[^A-Za-z\s]", "", text)` — the negated character class
  strips everything that *isn't* a letter or whitespace in one pass,
  rather than needing a separate substitution per punctuation character.
