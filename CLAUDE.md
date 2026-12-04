# Advent of Code (Python)

Solutions for Advent of Code, one folder per day, all written in the same functional style
on top of the tools in `modules/`. Every day of every year must look the same; when you
add or change a day, follow the `advent-of-code-day` skill in `.claude/skills/`.

## Layout

Everything of one day lives in one folder, `<year>/<DD>/` (zero-padded, `2024/07/`):

- `solution_<year>_<DD>.py`: the solution (`2024/07/solution_2024_07.py`), unique so it is easy to
  find in the editor.
- `input.txt`: the puzzle input (downloaded automatically with `SESSION` from `.env`, not in git).
- `examples.yaml`: the examples from the puzzle text, run as tests before the real input.

The loader finds `input.txt` and `examples.yaml` next to the solution that calls `solve`, so a day
runs straight from the PyCharm run button.

- `modules/`: the shared tools. `from modules import ...` exposes everything.
- `<year>/year_modules/`: tools that belong to one year only (the 2016 assembunny computer, the 2019
  Intcode computer), with an `__init__.py`. Import them as `from year_modules.intcode import Intcode`:
  `modules/__init__.py` puts the year folder of the running day on `sys.path`. In PyCharm the year
  folders are marked as Sources Root so the editor finds them too. Only tools that are used across
  years (List, Grid, bfs, ...) go in the root `modules/`.
- `dd`, `ddd` and `pp` (debugging) are added to builtins by `modules/__init__.py`: never import them.
  `__builtins__.pyi` gives the editor their types.
- `create_stub.py --year <year> --day <day> [--test]`: creates the day folder with the
  solution, downloads `input.txt` (and with `--test` adds `examples.yaml`).

## Running

```
python3 2024/07/solution_2024_07.py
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
