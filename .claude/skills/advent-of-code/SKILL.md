---
name: advent-of-code
description: Solve Advent of Code puzzles in this repository (leonardo3108/adventofcode), for any year and day, following its conventions — YYYY/day-DD.py with a docstring summary and explanation, example asserts, YYYY/input-DD.txt, README stars, and "YYYY day N: part one/two" commits. Use this skill whenever the user asks to solve, create, start or continue an Advent of Code day or part ("crie a solução do dia 4 de 2026", "faça a parte 2", "salvei o input", "deu certo, faça commit/push"), to set up a new year folder, to explain a solution better, or to mark stars in the READMEs — even if they don't say "Advent of Code" explicitly.
---

# Advent of Code in this repository

This repository is the root of the user's Advent of Code solutions. Years from 2026 on live
here as subfolders (`2026/`, `2027/`, ...); older years live in separate repositories
(`leonardo3108/adventofcode-YYYY`) and are only linked from the root `README.md`.

The user talks in Portuguese; reply in Portuguese. Code, docstrings, READMEs and commit
messages are in English, matching the older repositories.

## The cycle for each day

A day goes through these steps, usually across several user messages. Each step waits for
the user where noted — don't run ahead (e.g. don't commit before they confirm the answer).

1. **Read the puzzle.** Part One is public: run
   `python .claude/skills/advent-of-code/scripts/fetch_puzzle.py YYYY D`
   to print the text. Part Two only appears for a logged-in user who solved Part One, so ask
   the user to paste it (that has been the most reliable route). Logging in through the
   in-app browser or using Claude in Chrome are alternatives, but don't depend on them.
2. **Set up the year** if `YYYY/` doesn't exist yet — see "New year" below.
3. **Write `YYYY/day-DD.py`** (see "Solution file") with Part One, and run it. Every example
   in the puzzle must pass before touching the real input.
4. **Input.** Each user's input is different and requires login, so the user saves it to
   `YYYY/input-DD.txt` (from `https://adventofcode.com/YYYY/day/D/input`). Never try to
   fetch it with their session cookie. When they say it's saved, sanity-check it (line count,
   width, unexpected characters) and run the solution.
5. **Report the answer** in bold, with any check worth mentioning (e.g. no tie at the cut-off
   when picking "top 3"). The user submits it themselves — never submit answers.
6. **After the user confirms it's right** ("deu certo"): update the README stars and commit
   and push (see "Git"). Only then.
7. **Part Two**: when the user pastes the text, add it to the same file (keep Part One
   working), run examples + input, report, and repeat steps 5–6.

## Solution file

Model it on the existing days (`2026/day-01.py` … `day-03.py`); read one before writing a new
one. The shape:

```python
'''
--- Day N: Title ---
https://adventofcode.com/YYYY/day/N

Summary:
 - What the input is, in my own words.
 - Part One: what is asked.

Solution:
 - The idea and why it works, step by step.

--- Part Two ---          (added later)
Summary: ...
Solution: ...
'''

import os

def solve_part_one(...): ...

examples = {...: expected, ...}
for example, expected in examples.items():
    result = solve_part_one(example)
    assert result == expected, f"{example}: got {result}, expected {expected}"

input_file = os.path.join(os.path.dirname(__file__), 'input-DD.txt')
if not os.path.exists(input_file):
    print("input-DD.txt not found; examples passed")
else:
    data = open(input_file).read()
    print(f"Part One - <what it is>: {solve_part_one(data)}")
```

Why each part matters:

- **Summary in my own words, not the puzzle text.** Advent of Code asks people not to
  republish puzzle text. The old repos pasted it; this one doesn't. A link plus a summary is
  enough.
- **Explain the solution well.** The user explicitly asked for clearer explanations of
  non-obvious parts: say *why* the approach is correct, not just what the code does. For
  anything subtle (counting each thing once, greedy choices, geometry), include a small table
  or a step-by-step trace of one example from the puzzle. Add comments in the code on the
  lines that carry the idea.
- **Examples as asserts** run every time, so a later edit that breaks Part One is caught
  immediately. Put every example the puzzle gives, including the extra ones listed at the end.
- **Input path relative to `__file__`**, so the script works from any directory.
- **Output lines** start with `Part One - ` / `Part Two - `.
- Keep it plain Python (standard library first). Mention in the docstring when the size of
  the input is what makes a simple approach fast enough.

### Verifying before reporting

- Run the examples and the input; if the answer depends on a cut-off (top/bottom N), check for
  ties around it and say so.
- When the logic is tricky (rotations, deduplication, off-by-one heavy), cross-check against a
  brute force on small random cases. Keep that check in the scratchpad, not in the repo.

## READMEs

- `YYYY/README.md` has a `## Puzzles` list. Add `* [Day N](./day-DD.py) ⭐` when Part One is
  confirmed, and change it to `⭐⭐` when Part Two is confirmed.
- Root `README.md` has a `## Years` list, newest first. Years in this repo are written as
  `* [YYYY](./YYYY) (in this repository)`.

## New year

When the year folder doesn't exist:

1. Create `YYYY/README.md` from `assets/year-README.md` (replace `YYYY`).
2. Add `* [YYYY](./YYYY) (in this repository)` at the top of the `## Years` list in the root
   `README.md`.

These go in the same commit as that year's first solution.

## Git

- Work directly on `main` and push to `origin main` — this is the user's choice for this
  repo, no branches or PRs.
- Commit the solution, its input file and the README change together. Inputs are versioned,
  as in the older repositories.
- Messages: `YYYY day N: part one` / `YYYY day N: part two`. Add a short body when the approach
  is worth describing. Follow the session's attribution instructions for the trailer.
- If the user asks only to commit (no push), don't push.
- The LF→CRLF warnings on Windows are harmless.
