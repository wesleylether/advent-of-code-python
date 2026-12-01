import re
from itertools import product
from typing import Callable

from modules import Grid, List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[str, int, int, int, int]]
Actions = dict[str, Callable[[int], int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: (re.match(r"toggle|turn on|turn off", line)[0], *ints(line))
    )


def light_up(instructions: ParsedData, actions: Actions) -> Grid:
    grid = Grid(1000, 1000, 0)
    for action, x1, y1, x2, y2 in instructions:
        for position in product(range(x1, x2 + 1), range(y1, y2 + 1)):
            grid[position] = actions[action](grid[position])

    return grid


def part_one(data: ParsedData):
    return light_up(
        data,
        {
            "toggle": lambda light: 1 - light,
            "turn on": lambda _: 1,
            "turn off": lambda _: 0,
        },
    ).sum_values()


def part_two(data: ParsedData):
    return light_up(
        data,
        {
            "toggle": lambda light: light + 2,
            "turn on": lambda light: light + 1,
            "turn off": lambda light: max(0, light - 1),
        },
    ).sum_values()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
