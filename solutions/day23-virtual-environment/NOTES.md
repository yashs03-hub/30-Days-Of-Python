# Day 23 — Virtual environment

**Scheduled:** 23 November 2026

**Upstream material:** `../../23_Day_Virtual_environment`

## What I did

Did the literal exercise first — `flask_project/` with a real `venv` created
via `python -m venv venv`, Flask installed into it.

Then went further: `exercises.py` uses the stdlib `venv` module to create a
throwaway venv in a temp dir, install Flask into it, and compare `pip freeze`
output against the global miniconda environment side by side. Confirms
isolation programmatically rather than by eyeballing a `(venv)` prompt prefix.

## What tripped me up

Pasted the script directly into the Python REPL instead of a file first.
Got an IndentationError on the final `print()` calls. Root cause: a blank
line inside an indented block (e.g. after a `print()` call, before the next
statement) tells the interactive interpreter "this block is done" — it can't
look ahead to see more indented lines are coming. This silently closed
`def main():` early *and* closed the `with tempfile.TemporaryDirectory()`
block early, so even without the visible error, the script wouldn't have
run as intended. Fix: write multi-line scripts to a `.py` file and run with
`python3 file.py` — blank lines inside a block are harmless there since the
whole file is parsed before anything executes.

## Worth remembering

- `sys.prefix != sys.base_prefix` is the actual test Python uses to know
  it's running inside a venv (no need for a package to check this).
- The venv's `pip freeze` started empty and only grew to Flask's own 6
  dependencies after `pip install flask` — the global env's 362 packages
  were completely invisible to it.
- `tempfile.TemporaryDirectory()` as a context manager deletes the venv
  automatically on exit — confirmed by the "venv gone" print at the end, so
  nothing needed cleaning up or gitignoring by hand.

