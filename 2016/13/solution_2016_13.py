from itertools import takewhile

from modules import Direction, List, bfs, shortest_distance
from modules.advent_of_code import solve

ParsedData = int
Position = tuple[int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return int(data)


def is_open(favorite: int, position: Position) -> bool:
    x, y = position
    return (
        x >= 0
        and y >= 0
        and (x * x + 3 * x + 2 * x * y + y + y * y + favorite).bit_count() % 2 == 0
    )


def neighbors(favorite: int):
    return (
        lambda position: List(Direction.orthogonal())
        .map(lambda direction: direction.move(position))
        .filter(lambda target: is_open(favorite, target))
    )


def part_one(data: ParsedData, target):
    return shortest_distance((1, 1), neighbors(data), lambda p: p == tuple(target))


def part_two(data: ParsedData, steps):
    return List(
        takewhile(lambda s: s[1] <= steps, bfs((1, 1), neighbors(data)))
    ).length()


# Answers
# ==========================================================================
solve(part_one, parse, (31, 39))
solve(part_two, parse, 50)
