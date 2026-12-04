# Advent of Code

#### Solutions to the Advent of Code challenges

---

##### how to use

First create an .env file in the root directory with the following content:

```
SESSION=<your session cookie>
```

Then create a python file with the sub creator:

```
python3 create_stub.py --year <year> --day <day> [--test]
```

This creates one folder for the day with everything in it:

```
<year>
-- <DD>
---- solution_<year>_<DD>.py   your puzzle code (run it with the PyCharm run button)
---- input.txt                 your puzzle input (downloaded automatically, not in git)
---- examples.yaml             the examples from the puzzle text (with --test)
```

The test files only require the data and answer, but can have args or kwargs. If you do add them make sure to add them to the puzzle file as well. Args and kwargs are passed to the part functions only; `parse` always receives just the raw input.

Example:

```yaml
part_one:
    - data: &data |
        1
        2
        3
      answer: 2
      args: [1] # optional
      kwargs: # optional
        key: value
```
---
```python
from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


def parse(data) -> ParsedData:
    return lines(data)


def part_one(data: ParsedData, count, key):
    return data.length()


def part_two(data: ParsedData, count, key):
    return 0


solve(part_one, parse, 5, key="value")
```

See `CLAUDE.md` for the code style and the tools in `modules/`.


The solution prints the results and downloads the input file for you when it is missing.