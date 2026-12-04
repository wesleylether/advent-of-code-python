from itertools import accumulate

from modules import List
from modules.advent_of_code import solve

ParsedData = int
SIZE = 300


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return int(data)


def power(serial: int, x: int, y: int) -> int:
    rack = x + 10
    return (rack * y + serial) * rack // 100 % 10 - 5


def summed_area(serial: int) -> list[list[int]]:
    """table[y][x] is the total power of all cells left of and above (x, y)."""
    table = [[0] * (SIZE + 1)]
    for y in range(1, SIZE + 1):
        row = accumulate((power(serial, x, y) for x in range(1, SIZE + 1)), initial=0)
        table.append([above + left for above, left in zip(table[-1], row)])
    return table


def best_square(table: list[list[int]], size: int) -> tuple[int, int, int, int]:
    """(total power, x, y, size) of the best square with this size."""
    return (
        List(range(1, SIZE - size + 2))
        .cartesian(range(1, SIZE - size + 2))
        .map(
            lambda p: (
                table[p[1] + size - 1][p[0] + size - 1]
                - table[p[1] - 1][p[0] + size - 1]
                - table[p[1] + size - 1][p[0] - 1]
                + table[p[1] - 1][p[0] - 1],
                p[0],
                p[1],
                size,
            )
        )
        .max()
    )


def part_one(data: ParsedData):
    _, x, y, _ = best_square(summed_area(data), 3)
    return f"{x},{y}"


def part_two(data: ParsedData):
    table = summed_area(data)
    _, x, y, size = List(range(1, SIZE + 1)).map(lambda s: best_square(table, s)).max()
    return f"{x},{y},{size}"


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
