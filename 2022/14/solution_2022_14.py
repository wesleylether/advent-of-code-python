from itertools import count

from modules import ints, lines
from modules.advent_of_code import solve

Position = tuple[int, int]
ParsedData = frozenset[Position]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rock = set()
    for path in lines(data).map(ints):
        for (x1, y1), (x2, y2) in path.chunk(2).map(tuple).pairs():
            for x in range(min(x1, x2), max(x1, x2) + 1):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    rock.add((x, y))
    return frozenset(rock)


def pour(rock: ParsedData, has_floor: bool) -> int:
    """Units of sand that come to rest before sand falls into the abyss or blocks the source."""
    blocked, bottom = set(rock), max(y for _, y in rock) + 1
    for unit in count():
        x, y = 500, 0
        if (x, y) in blocked:
            return unit
        while True:
            if y == bottom:
                if not has_floor:
                    return unit
                break
            below = next(
                (
                    target
                    for target in ((x, y + 1), (x - 1, y + 1), (x + 1, y + 1))
                    if target not in blocked
                ),
                None,
            )
            if below is None:
                break
            x, y = below
        blocked.add((x, y))


def part_one(data: ParsedData):
    return pour(data, has_floor=False)


def part_two(data: ParsedData):
    return pour(data, has_floor=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
