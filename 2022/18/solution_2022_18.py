from modules import List, bfs, ints, lines
from modules.advent_of_code import solve

Cube = tuple[int, int, int]
ParsedData = frozenset[Cube]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return frozenset(lines(data).map(ints).map(tuple))


def sides(cube: Cube) -> List[Cube]:
    x, y, z = cube
    return List(
        [
            (x + 1, y, z),
            (x - 1, y, z),
            (x, y + 1, z),
            (x, y - 1, z),
            (x, y, z + 1),
            (x, y, z - 1),
        ]
    )


def part_one(data: ParsedData):
    return List(data).map(sides).chain().count_if(lambda side: side not in data)


def part_two(data: ParsedData):
    # Flood the air around the droplet (within a box one larger than it).
    low = min(min(cube) for cube in data) - 1
    high = max(max(cube) for cube in data) + 1

    def air(cube: Cube):
        return sides(cube).filter(
            lambda c: c not in data and all(low <= v <= high for v in c)
        )

    outside = {cube for cube, _ in bfs((low, low, low), air)}
    return List(data).map(sides).chain().count_if(lambda side: side in outside)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
