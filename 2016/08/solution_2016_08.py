import re
from itertools import product

from modules import Grid, List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[str, int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: (re.search(r"rect|row|column", line)[0], *ints(line))
    )


def apply(screen: Grid, instruction: tuple[str, int, int]) -> Grid:
    screen = screen.copy()
    match instruction:
        case ("rect", width, height):
            for position in product(range(width), range(height)):
                screen[position] = "#"
        case ("row", y, by):
            row = screen.rows()[y]
            for x in range(screen.width):
                screen[(x + by) % screen.width, y] = row[x]
        case ("column", x, by):
            column = screen.columns()[x]
            for y in range(screen.height):
                screen[x, (y + by) % screen.height] = column[y]

    return screen


def display(instructions: ParsedData, width: int, height: int) -> Grid:
    return instructions.reduce(apply, Grid(width, height, " "))


def part_one(data: ParsedData, width, height):
    return display(data, width, height).count_value("#")


def part_two(data: ParsedData, width, height):
    return f"\n{display(data, width, height)}"


# Answers
# ==========================================================================
solve(part_one, parse, 50, 6)
solve(part_two, parse, 50, 6)
