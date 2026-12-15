# Advent of Code

## About

Advent of Code is an Advent calendar of small programming puzzles for a variety of skill sets and skill levels that can be solved in any programming language.

<https://adventofcode.com/about>

This is the root repository for my personal solutions to the puzzles, across all the years I've played.

## Years

* [2026](./2026) (in this repository)
* [2025](https://github.com/leonardo3108/adventofcode-2025)
* [2024](https://github.com/leonardo3108/adventofcode-2024)
* [2023](https://github.com/leonardo3108/adventofcode-2023)
* [2022](https://github.com/leonardo3108/adventofcode-2022)
* [2021](https://github.com/leonardo3108/adventofcode-2021)
* [2020](https://github.com/leonardo3108/adventofcode-2020)
* [2015](https://github.com/leonardo3108/adventofcode-2015)

## Claude Code skill

From 2026 on, the puzzles are solved with the help of [Claude Code](https://claude.com/claude-code), using the project skill [`advent-of-code`](./.claude/skills/advent-of-code/SKILL.md). It describes the workflow and conventions of this repository:

* one folder per year (`YYYY/`), with a README listing the solved days and their stars;
* one solution per day in `YYYY/day-DD.py`, with a summary of the puzzle, an explanation of the approach and the puzzle examples as asserts;
* the puzzle input in `YYYY/input-DD.txt`;
* one commit per part (`YYYY day N: part one` / `part two`), after the answer is accepted.

The skill also includes a [script](./.claude/skills/advent-of-code/scripts/fetch_puzzle.py) that prints the public text of a puzzle (Part One) and a [template](./.claude/skills/advent-of-code/assets/year-README.md) for the README of a new year.

### How to use the skill

The skill lives inside this repository, so there is nothing to install: open Claude Code (CLI, desktop app or IDE extension) with this folder as the working directory and the skill is available. Claude picks it up by itself when you ask about a puzzle; you can also call it explicitly with `/advent-of-code`.

A typical day, with the messages sent to Claude (any language works; these are the ones used so far):

1. **Ask for the solution** — `crie a solução do dia 4 de 2026`
   Claude reads the public puzzle text, writes `2026/day-04.py` for Part One and checks it against the puzzle examples. If the year folder doesn't exist yet, it creates it (README from the template, link in this README).
2. **Save your input** — download it from `https://adventofcode.com/YYYY/day/D/input` (you need to be logged in; every user has a different input) into `YYYY/input-DD.txt`, then tell Claude: `salvei o input`
   Claude checks the file, runs the solution and gives you the answer.
3. **Submit the answer** on the Advent of Code site yourself. Claude never submits answers.
4. **Confirm and save** — `deu certo, faça commit/push`
   Claude marks ⭐ in the year README, commits (`YYYY day N: part one`) and pushes.
5. **Part Two** — the text only shows up for your logged-in account, so copy it from the puzzle page and paste it: `agora faça a parte 2 do dia 4. segue o texto: <pasted text>`
   Claude adds Part Two to the same file, runs the examples and your input, and gives you the answer.
6. **Submit, confirm and save again** — `deu certo, marque ⭐⭐ e faça commit/push`

Other things you can ask:

* `explique melhor a parte 2 (no código)` — a more detailed explanation in the docstring and comments.
* `faça commit` (without push) — commit only; push later with `faça push`.
* Print a puzzle's public text without Claude:

  ```
  python .claude/skills/advent-of-code/scripts/fetch_puzzle.py 2026 4
  ```

To change how the skill works (conventions, steps, templates), edit the files in [`.claude/skills/advent-of-code/`](./.claude/skills/advent-of-code/) and commit them like any other file.

## Links from Advent of Code

* Home: https://adventofcode.com
* Events: https://adventofcode.com/events
* Support: https://adventofcode.com/support
