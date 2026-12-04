from itertools import count, islice
from typing import Iterator

from modules import Direction, manhattan
from modules.advent_of_code import solve

ParsedData = int
Position = tuple[int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return int(data)


def spiral() -> Iterator[Position]:
    """Squares of the spiral in order: right 1, up 1, left 2, down 2, right 3, ..."""
    position, direction = (0, 0), Direction.Right
    yield position
    for length in count(1):
        for _ in range(2):
            for _ in range(length):
                position = direction.move(position)
                yield position
            direction = direction.turn_left()


def stress_test(target: int) -> int:
    values = {(0, 0): 1}
    for x, y in islice(spiral(), 1, None):
        values[x, y] = sum(
            values.get((x + dx, y + dy), 0) for dx in (-1, 0, 1) for dy in (-1, 0, 1)
        )
        if values[x, y] > target:
            return values[x, y]


def part_one(data: ParsedData):
    return manhattan(next(islice(spiral(), data - 1, None)), (0, 0))


def part_two(data: ParsedData):
    return stress_test(data)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
