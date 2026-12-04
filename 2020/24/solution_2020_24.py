import re

from modules import List, life_step, lines
from modules.advent_of_code import solve

# Axial hex coordinates.
STEPS = {
    "e": (1, 0),
    "w": (-1, 0),
    "ne": (1, -1),
    "nw": (0, -1),
    "se": (0, 1),
    "sw": (-1, 1),
}

Tile = tuple[int, int]
ParsedData = frozenset[Tile]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # The black tiles: the ones flipped an odd number of times.
    def tile(line: str) -> Tile:
        steps = List(re.findall(r"e|w|ne|nw|se|sw", line)).map(STEPS.get)
        return steps.reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]), (0, 0))

    flips = lines(data).map(tile).counts()
    return frozenset(tile for tile, count in flips.items() if count % 2)


def neighbors(tile: Tile) -> List[Tile]:
    return List(STEPS.values()).map(lambda d: (tile[0] + d[0], tile[1] + d[1]))


def part_one(data: ParsedData):
    return len(data)


def part_two(data: ParsedData, days=100):
    return len(
        List(range(days)).reduce(
            lambda black, _: life_step(black, neighbors, born=(2,), survives=(1, 2)),
            data,
        )
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
