from itertools import count

from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def positions(robots: ParsedData, seconds: int, width: int, height: int) -> List:
    return robots.star_map(
        lambda px, py, vx, vy: (
            (px + vx * seconds) % width,
            (py + vy * seconds) % height,
        )
    )


def quadrant(position, width: int, height: int) -> tuple[bool, bool] | None:
    x, y = position
    if x == width // 2 or y == height // 2:
        return None

    return x < width // 2, y < height // 2


def part_one(data: ParsedData, width, height):
    return List(
        positions(data, 100, width, height)
        .map(lambda position: quadrant(position, width, height))
        .filter(lambda q: q is not None)
        .counts()
        .values()
    ).product()


def part_two(data: ParsedData, width, height):
    """The tree appears at the first second where no two robots overlap."""
    return next(
        second
        for second in count(1)
        if len(positions(data, second, width, height).to_set()) == len(data)
    )


# Answers
# ==========================================================================
solve(part_one, parse, width=101, height=103)
solve(part_two, parse, width=101, height=103)
