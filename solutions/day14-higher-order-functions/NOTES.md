# Day 14 — Higher order functions

**Scheduled:** 14 November 2026

**Upstream material:** `../../14_Day_Higher_order_functions`

## What I did

All three levels. Level 1: explained map/filter/reduce and
HOF/closure/decorator, defined named `square`/`is_even`/`add` functions and
ran them through `map`/`filter`/`reduce`, then plain for-loops over
`countries`/`names`/`numbers`. Level 2: map/filter with lambdas, a chained
`map → filter → reduce` pipeline, `get_string_lists`, a reduce-based sum,
`format_countries_sentence`, `categorize_countries`,
`count_countries_by_starting_letter`, `get_first_ten_countries`,
`get_last_ten_countries`. Level 3: sorting `countries-data.py` by
name/capital/population, then `get_top_languages` and
`get_top_populated_countries` for the ten most spoken languages and ten most
populated countries.

## What tripped me up

- `format_countries_sentence` hit `SyntaxError: unterminated f-string
  literal` — the closing `"` on the `return` line was missing. Self-caught
  and fixed on the next attempt.
- Several self-caught `NameError`s from typos the REPL's "Did you mean"
  suggestion fixed immediately: `sountries` → `countries`,
  `countries_six_more` → `countries_six_or_more`,
  `countries_starts_with_e` → `countries_start_with_e`, `chained_results` →
  `chained_result`.
- `get_top_languages` took three attempts to land:
  1. `IndentationError` on the line after `tally_lang`'s `return acc` —
     caused by a "blank" continuation line in the pasted REPL input that
     actually had trailing whitespace on it, which confused the REPL's
     indentation tracking inside the multi-line `def`.
  2. A second attempt compiled fine but was **incomplete** — it ended right
     after `lang_counts = reduce(...)` with no `return`, so calling it
     would have silently given back `None`.
  3. Third attempt was the complete, correct version (tally → sort →
     slice → return), and redefining the function overwrote the broken
     second version in the namespace.
  Along the way, trying to patch the first broken attempt by reconstructing
  `all_langs` at the top level failed twice — first `all_langs` itself
  wasn't defined (it only existed inside the uncalled function's local
  scope), then `data` wasn't defined either (it's just that function's own
  parameter name, not a global).

## Worth remembering

- A function's body doesn't run until it's *called* — defining
  `get_top_languages` doesn't create `all_langs`, `data`, or anything else
  inside it at the top level. Those names only exist while the function is
  executing.
- Pasting multi-line code into a plain REPL is fragile in a way a `.py`
  file isn't: a line with only whitespace is still *content* to the
  parser's indentation tracker, not a clean dedent signal.
- Redefining a function with the same name simply replaces it in the
  namespace — handy for iterating on a broken definition in the REPL
  without restarting.
- `.get(key) or default` (from Day 11) earns its keep here:
  `sorted_by_capital` sorts the handful of territories with no `capital`
  field first, via `.get('capital') or ''`, instead of crashing on `None`.
