from modules import Grid, List, find_cycle, life_step
from modules.advent_of_code import solve

SIZE, CENTER = 5, (2, 2)

ParsedData = frozenset[tuple[int, int]]
# A bug in the recursive grids: (level, x, y).
Tile = tuple[int, int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return frozenset(Grid.from_string(data).find_all("#"))


def evolve(bugs: frozenset, neighbors) -> frozenset:
    """A bug survives with exactly one bug next to it; an empty tile gets
    infested with one or two."""
    return life_step(bugs, neighbors, born=(1, 2), survives=(1,))


def flat_neighbors(position: tuple[int, int]) -> List[tuple[int, int]]:
    x, y = position
    around = List([(x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)])
    return around.filter(lambda p: 0 <= p[0] < SIZE and 0 <= p[1] < SIZE)


def recursive_neighbors(tile: Tile) -> List[Tile]:
    level, x, y = tile
    result = List()
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        nx, ny = x + dx, y + dy
        if not (0 <= nx < SIZE and 0 <= ny < SIZE):
            result.append((level - 1, CENTER[0] + dx, CENTER[1] + dy))
        elif (nx, ny) == CENTER:
            # Into the middle: the whole touching edge of the grid one level in.
            side = 0 if dx + dy == 1 else SIZE - 1
            edge = [(side, i) if dx else (i, side) for i in range(SIZE)]
            result.extend((level + 1, ex, ey) for ex, ey in edge)
        else:
            result.append((level, nx, ny))

    return result


def part_one(data: ParsedData):
    offset, _, states = find_cycle(data, lambda bugs: evolve(bugs, flat_neighbors))
    return sum(2 ** (y * SIZE + x) for x, y in states[offset])


def part_two(data: ParsedData, minutes=200):
    bugs = frozenset((0, x, y) for x, y in data)
    return len(
        List(range(minutes)).reduce(lambda b, _: evolve(b, recursive_neighbors), bugs)
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
