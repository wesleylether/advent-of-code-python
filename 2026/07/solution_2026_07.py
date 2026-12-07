import re
from dataclasses import dataclass

from modules import List, lines, solve_linear
from modules.advent_of_code import solve

Position = tuple[int, int]


@dataclass(frozen=True)
class At:
    x: int
    y: int


@dataclass(frozen=True)
class From:
    dx: int
    dy: int
    other: str


@dataclass(frozen=True)
class Between:
    a: str
    b: str


Definition = At | From | Between
ParsedData = List[tuple[str, Definition]]

PATTERNS = [
    (re.compile(r"(\w+) is at (-?\d+),(-?\d+)"), lambda x, y: At(int(x), int(y))),
    (
        re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)"),
        lambda dx, dy, other: From(int(dx), int(dy), other),
    ),
    (re.compile(r"(\w+) is between (\w+) and (\w+)"), lambda a, b: Between(a, b)),
]


# Start coding here
# ==========================================================================
def definition(line: str) -> tuple[str, Definition]:
    """The name on a line and how its position is defined (one regex per line kind)."""
    for pattern, build in PATTERNS:
        if match := pattern.fullmatch(line):
            name, *values = match.groups()
            return name, build(*values)
    raise ValueError(f"Unknown line: {line}")


def parse(data) -> ParsedData:
    return lines(data).map(definition)


def equation(name: str, rule: Definition) -> tuple[dict, tuple]:
    """A line as a linear equation in the positions: `{name: coefficient}, (x, y)`."""
    match rule:
        case At(x, y):
            return {name: 1}, (x, y)
        case From(dx, dy, other):
            return {name: 1, other: -1}, (dx, dy)
        case Between(a, b):
            return {name: 2, a: -1, b: -1}, (0, 0)


def positions(data: ParsedData) -> dict[str, Position]:
    """Every position the lines pin down.

    A name can be on several lines and lines can refer back and forth (and in circles),
    so solve all lines together as one linear system instead of resolving them one by one.
    """
    solved = solve_linear(data.star_map(equation))
    return {name: (int(x), int(y)) for name, (x, y) in solved.items()}


def location(data: ParsedData, name: str) -> str:
    x, y = positions(data)[name]
    return f"{x},{y}"


def part_one(data: ParsedData):
    return location(data, "SHOVEL")


def part_two(data: ParsedData):
    return location(data, "X")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
