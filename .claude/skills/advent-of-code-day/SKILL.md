---
name: advent-of-code-day
description: Write, solve or refactor an Advent of Code day in this project, in the house style with the tools from modules/ (List, Grid, Direction, lines/ints/blocks). Use for every new day and every change to an existing <year>/<DD>/solution_<year>_<DD>.py.
---

# Writing an Advent of Code day

## 1. The file

Start from `python3 create_stub.py --year <year> --day <day> --test` and keep this exact shape:

```python
import re  # stdlib, only what is used

from modules import List, ints, lines  # tools, only what is used
from modules.advent_of_code import solve

ParsedData = List[List[int]]  # always declare the parsed type


# dataclasses / constants go here too


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def helper(...):  # small, named, pure helpers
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
- Put the examples from the puzzle in `examples.yaml` in the day folder (`<year>/<DD>/examples.yaml`):

```yaml
part_one:
  - data: &data |
      1,2
      3,4
    answer: 10
    args: [ 2 ]          # optional

part_two:
  - data: *data
    answer: 24
```

## 2. Style

Prefer a chain over a loop with an accumulator:

| Instead of                                           | Write                                                |
|------------------------------------------------------|------------------------------------------------------|
| `for line in data.splitlines(): ...append(int(...))` | `lines(data).map(int)`                               |
| `re.findall(r"-?\d+", line)` + `map(int, ...)`       | `ints(line)`                                         |
| `data.split("\n\n")`                                 | `blocks(data)`                                       |
| `count = 0; for x in xs: if ok(x): count += 1`       | `xs.count_if(ok)`                                    |
| `total = 0; for a, b in pairs: total += a * b`       | `pairs.star_map(operator.mul).sum()`                 |
| `sorted(xs, reverse=True)[:3]` then multiply         | `xs.largest(3).product()`                            |
| `[xs[i + 1] - xs[i] for i in ...]`                   | `xs.diffs()`                                         |
| nested `for` over two lists                          | `xs.cartesian(ys).star_map(...)`                     |
| `Counter(xs).most_common(3)` values                  | `xs.most_common(3)`                                  |
| repeated state update `for _ in range(n)`            | `List(range(n)).reduce(lambda s, _: step(s), start)` |

A plain `while`/`for` loop is fine for searches and simulations (BFS, Dijkstra, a VM), but keep
it inside a named helper and keep the parts themselves short chains.

## 3. Tools (`from modules import ...`)

**Parsing** (`modules/parsing.py`): `lines(data)`, `blocks(data)` (split on empty lines),
`ints(text, signed=True)`, `digits(text)`. All return `List`. `restore_first_line(data)` puts back
the leading spaces that loading strips from the first line (for drawings that start with spaces).

**`List`** (`modules/data_structures/list.py`), every method returns a new `List` unless it returns a value:

- transform: `map`, `star_map`, `enumerate_map`, `map_each`, `star_map_each`, `filter`, `star_filter`,
  `sort(key=, reverse=)`, `reverse`, `unique`, `flatten` (deep), `chain` (one level), `transpose`, `rotate`, `flip`,
  `deepcopy`
- slices and groups: `window(n)`, `chunk(n)`, `pairs()`, `diffs()`, `group_by(func)` (dict of Lists),
  `group_runs(key)`, `zip(*others)`, `cartesian(*others, repeat=)`, `combinations(r)`, `permutations(r)`
- reduce: `sum`, `product`, `min/max(key=, default=)`, `mean`, `median`, `reduce(func, initial)`,
  `accumulate(func, initial)`, `count_if(func)`, `star_count_if(func)`, `any/all/none(func)`,
  `counts()` (Counter), `most_common(n)`, `least_common(n)`, `largest(n)`, `smallest(n)`
- access: `first(default)`, `first_repeat(default)`, `last(default)`, `find(func, default=None)`, `length()`,
  `join(sep)`, `to_set()`, `to_dict()`, `swap_items(i, j)`
- shapes: `orientations()` (all 8 rotations and flips of a 2D list)

**`Grid`** (`modules/data_structures/grid.py`): `Grid.from_string(data, GridValueType.Int)`,
`Grid(width, height, default, overlap=False)`, `grid[x, y]`, `grid.get(pos, default)`, `pos in grid`,
`for value, (x, y) in grid`, `neighbors(pos, GridOrientation.Orthogonal | .All | ...)` (set of
`(value, pos)`), `adjacent(pos, orientations)` (values), `search(value)` / `find(value)`,
`find_all(value)` (List), `count_value(value)`, `count(func(value, pos))`, `sum_values()`,
`rows()`, `columns()`, `values()`, `positions()`, `copy()`, `is_valid(pos)`,
`regions(key=None, orientations)` (List of connected sets of positions with the same value or key),
`Grid.from_points(points, value="#")` (draw a set of points, e.g. for letters in an answer).

**`Direction`** (`modules/enums.py`, y grows downwards): `Up`, `Right`, `Down`, `Left` and the
diagonals; `.move(pos, steps=1)`, `.turn_right()`, `.turn_left()`, `.opposite()`, `.dx`, `.dy`,
`Direction.orthogonal()`, `Direction.from_arrow("^")`. Also `Flip`, `Rotation`, `Navigation`.

**Math** (`modules/math/math.py`): `distance` (Euclidean), `manhattan`, `combine(array, k)`,
`integer_distribution(total, parts)`, `merge_ranges(ranges)` (inclusive `(start, end)` tuples),
`min_cost_assignment(costs)` (cheapest way to give every row its own column, Hungarian algorithm).

**Search** (`modules/search.py`): `bfs(start, neighbors)` yields `(state, distance)` lazily (use `takewhile` / `next` to
stop early), `shortest_distance(start, neighbors, is_goal)`,
`dijkstra(start, neighbors, is_goal)` (`neighbors(state)` gives `(next, cost)`, returns the lowest cost),
`dijkstra_distances(start, neighbors)` (dict of the lowest cost to every reachable state),
`a_star(start, neighbors, is_goal, heuristic)` (Dijkstra guided by a lower bound on the cost left),
`find_cycle(start, step)` → `(offset, length, states)`, `nth_state(start, step, n)` (the state after
`n` steps, skipping ahead once the states repeat: for "after a billion steps" puzzles).

**Hashing** (`modules/hashing.py`): `md5(text, rounds=1)` hex digest (rounds for key stretching).

**Cellular automata** (`modules/automaton.py`): `life_step(alive, neighbors, born=(3,), survives=(2, 3))`
gives the next set of live cells (Game of Life style puzzles, also on infinite or odd grids).

**Graphs** (`modules/data_structures/paths.py`): `Paths(graph).count_paths(a, b)`,
`count_paths_via(start, a, b, end)`, `shortest_path_len(a, b)`.

**Debugging** (builtins, no import needed): `pp(x)` pretty-prints, `dd(x)` prints and exits,
`ddd(x)` pretty-prints and exits. Remove them before a day is finished.

**Year tools** (in `modules/`, but not exported by `from modules import ...`: import them by name,
`from modules.<name> import ...`; they only exist for the days of that year):

**Assembunny** (`modules/assembunny.py`, 2016 days 12/23/25): `Assembunny.from_string(data)`,
`.run(a=7)` (final registers), `.output(a=1)` (iterator of `out` values).

**Elfcode** (`modules/elfcode.py`, 2018 days 16/19/21): `OPCODES`, `execute(opcode, registers, a, b, c)`,
`Elfcode.from_string(data)`, `.run(registers, stop_at=None)`.

**Intcode** (`modules/intcode.py`, 2019): `Intcode.from_string(data)`, `.run(*inputs)` (List of outputs;
stops when it halts or needs input, `.halted`), `.ascii(text)` for the ASCII puzzles, `.copy()`.

**Knot hash** (`modules/knot_hash.py`, 2017 days 10/14): `knot(lengths, size=256, rounds=1)`,
`knot_hash(text)`.

## 4. Extending the tools

When a day needs something that days of other years could use too (a new `List` method, a grid
query, a parser), add it to the right module in `modules/` with a short docstring and use it from
the day. Something that only the days of one year share (a puzzle computer, a puzzle hash) goes in
its own `modules/<name>.py`, is not added to `modules/__init__.py` and is imported as
`from modules.<name> import ...`. Keep
methods chainable: return `List` for collections. Update the tool list above when you add one.

## 5. Checking

1. Run the day: `python3 <year>/<DD>/solution_<year>_<DD>.py` (or the run button in PyCharm). The yaml tests run first
   and must pass.
2. When refactoring, write down both answers first and confirm they are unchanged afterwards.
3. `black <file>` and `ruff check --select F,I <file>` must be clean (no unused imports).
