# Advent of Code (Python)

Solutions for Advent of Code, one file per day, all written in the same functional style
on top of the tools in `modules/`. Every day of every year must look the same; when you
add or change a day, follow the `advent-of-code-day` skill in `.claude/skills/`.

## Layout

- `<year>/<day>.py`: the solution for one day (`2024/07.py`).
- `input/<year>/<day>.txt`: the puzzle input (downloaded automatically with `SESSION` from `.env`).
- `input/<year>/<day>.yaml`: the examples from the puzzle text, run as tests before the real input.
- `modules/`: the shared tools. `from modules import ...` exposes everything.
- `create_stub.py --year <year> --day <day> [--test]`: creates the day file (and the yaml).

## Running

```
python3 2024/07.py
```

`solve(part, parse, *args, **kwargs)` first runs the yaml tests, then the real input. A failing
test raises an `AssertionError`, so keep the yaml answers correct.

## Rules

- Every day has `ParsedData`, `parse`, `part_one`, `part_two` (day 25 / the last day: only `part_one`)
  and the two `# ===` section headers, exactly like `create_stub.py` generates.
- `parse(data)` only receives the raw input. Extra puzzle arguments (a size, a number of steps)
  go to the parts: `solve(part_one, parse, steps=100)` → `part_one(data, steps)`.
- Parts are pure: they never mutate `data`, never use globals and never depend on the other part
  having run. If part two needs part one's answer, call `part_one(data)`.
- Functional chaining with `List` over loops and accumulators:
  `lines(data).map(ints).map(sum).most_common(3).product()`.
- Reuse the tools. If something reusable is missing, add it to `modules/` (with a docstring)
  instead of writing a one-off helper in a day.
- Use `@dataclass` for structured data (no pydantic, no plain classes with hand-written `__init__`).
- No unused imports, no debug calls (`dd`, `pp`) left in finished days, no prints in parts.
- Format with `black`; sort imports like `ruff --select I` (stdlib, blank line, `modules`).

## Refactoring a day

Record both answers before you change anything and check they are identical afterwards.
Never change a day's answer without saying so.
