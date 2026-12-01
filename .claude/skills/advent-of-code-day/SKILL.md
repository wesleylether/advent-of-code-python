---
name: advent-of-code-day
description: Write, solve or refactor an Advent of Code day in this project, in the house style with the tools from modules/ (List, Grid, Direction, lines/ints/blocks). Use for every new day and every change to an existing <year>/<day>.py.
---

# Writing an Advent of Code day

## 1. The file

Start from `python3 create_stub.py --year <year> --day <day> --test` and keep this exact shape:

```python
import re                                  # stdlib, only what is used

from modules import List, ints, lines      # tools, only what is used
from modules.advent_of_code import solve

ParsedData = List[List[int]]               # always declare the parsed type
                                           # dataclasses / constants go here too


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def helper(...):                           # small, named, pure helpers
    ...


def part_one(data: ParsedData):
    return data.map(sum).max()


def part_two(data: ParsedData):
    return data.map(sum).largest(3).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
```

- `parse(data)` takes only the raw input and returns `ParsedData`.
- Puzzle arguments go to the parts only: `solve(part_one, parse, 1000)` → `def part_one(data: ParsedData, connections)`.
  The yaml tests pass them with `args:` / `kwargs:`.
- Parts are pure functions of `data` (copy a `Grid` with `.copy()` before mutating it).
- Put the examples from the puzzle in `input/<year>/<day>.yaml`:

```yaml
part_one:
    -   data: &data |
            1,2
            3,4
        answer: 10
        args: [2]          # optional

part_two:
    -   data: *data
        answer: 24
```

## 2. Style

Prefer a chain over a loop with an accumulator:

| Instead of | Write |
| --- | --- |
| `for line in data.splitlines(): ...append(int(...))` | `lines(data).map(int)` |
| `re.findall(r"-?\d+", line)` + `map(int, ...)` | `ints(line)` |
| `data.split("\n\n")` | `blocks(data)` |
| `count = 0; for x in xs: if ok(x): count += 1` | `xs.count_if(ok)` |
| `total = 0; for a, b in pairs: total += a * b` | `pairs.star_map(operator.mul).sum()` |
| `sorted(xs, reverse=True)[:3]` then multiply | `xs.largest(3).product()` |
| `[xs[i + 1] - xs[i] for i in ...]` | `xs.diffs()` |
| nested `for` over two lists | `xs.cartesian(ys).star_map(...)` |
| `Counter(xs).most_common(3)` values | `xs.most_common(3)` |
| repeated state update `for _ in range(n)` | `List(range(n)).reduce(lambda s, _: step(s), start)` |

A plain `while`/`for` loop is fine for searches and simulations (BFS, Dijkstra, a VM), but keep
it inside a named helper and keep the parts themselves short chains.

## 3. Tools (`from modules import ...`)

**Parsing** (`modules/parsing.py`): `lines(data)`, `blocks(data)` (split on empty lines),
`ints(text, signed=True)`, `digits(text)`. All return `List`.

**`List`** (`modules/data_structures/list.py`), every method returns a new `List` unless it returns a value:

- transform: `map`, `star_map`, `enumerate_map`, `map_each`, `star_map_each`, `filter`, `star_filter`,
  `sort(key=, reverse=)`, `reverse`, `unique`, `flatten` (deep), `chain` (one level), `transpose`, `rotate`, `flip`, `deepcopy`
- slices and groups: `window(n)`, `chunk(n)`, `pairs()`, `diffs()`, `group_by(func)` (dict of Lists),
  `group_runs(key)`, `zip(*others)`, `cartesian(*others, repeat=)`, `combinations(r)`, `permutations(r)`
- reduce: `sum`, `product`, `min/max(key=, default=)`, `mean`, `median`, `reduce(func, initial)`,
  `accumulate(func, initial)`, `count_if(func)`, `star_count_if(func)`, `any/all/none(func)`,
  `counts()` (Counter), `most_common(n)`, `least_common(n)`, `largest(n)`, `smallest(n)`
- access: `first(default)`, `last(default)`, `find(func, default=None)`, `length()`, `join(sep)`, `to_set()`, `to_dict()`, `swap_items(i, j)`

**`Grid`** (`modules/data_structures/grid.py`): `Grid.from_string(data, GridValueType.Int)`,
`Grid(width, height, default, overlap=False)`, `grid[x, y]`, `grid.get(pos, default)`, `pos in grid`,
`for value, (x, y) in grid`, `neighbors(pos, GridOrientation.Orthogonal | .All | ...)` (set of
`(value, pos)`), `adjacent(pos, orientations)` (values), `search(value)` / `find(value)`,
`find_all(value)` (List), `count_value(value)`, `count(func(value, pos))`, `sum_values()`,
`rows()`, `columns()`, `values()`, `positions()`, `copy()`, `is_valid(pos)`.

**`Direction`** (`modules/enums.py`, y grows downwards): `Up`, `Right`, `Down`, `Left` and the
diagonals; `.move(pos, steps=1)`, `.turn_right()`, `.turn_left()`, `.opposite()`, `.dx`, `.dy`,
`Direction.orthogonal()`, `Direction.from_arrow("^")`. Also `Flip`, `Rotation`, `Navigation`.

**Math** (`modules/math/math.py`): `distance` (Euclidean), `manhattan`, `combine(array, k)`,
`integer_distribution(total, parts)`.

**Graphs** (`modules/data_structures/paths.py`): `Paths(graph).count_paths(a, b)`,
`count_paths_via(start, a, b, end)`, `shortest_path_len(a, b)`.

**Debugging** (`modules.advent_of_code`): `pp(x)` pretty-prints, `dd(x)` prints and exits. Remove
them before a day is finished.

## 4. Extending the tools

When a day needs something that another day could use too (a new `List` method, a grid query,
a parser), add it to the right module with a short docstring and use it from the day. Keep
methods chainable: return `List` for collections. Update the tool list above when you add one.

## 5. Checking

1. Run the day: `python3 <year>/<day>.py`. The yaml tests run first and must pass.
2. When refactoring, write down both answers first and confirm they are unchanged afterwards.
3. `black <file>` and `ruff check --select F,I <file>` must be clean (no unused imports).
