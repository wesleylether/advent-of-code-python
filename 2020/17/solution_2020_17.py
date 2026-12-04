from modules import Grid, List, life_step
from modules.advent_of_code import solve

ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data).find_all("#")


def neighbors(cube: tuple[int, ...]) -> List[tuple[int, ...]]:
    offsets = List([-1, 0, 1]).cartesian(repeat=len(cube))
    return offsets.filter(any).map(lambda d: tuple(c + o for c, o in zip(cube, d)))


def boot(active: ParsedData, dimensions: int) -> int:
    cubes = frozenset((x, y) + (0,) * (dimensions - 2) for x, y in active)
    return len(List(range(6)).reduce(lambda c, _: life_step(c, neighbors), cubes))


def part_one(data: ParsedData):
    return boot(data, 3)


def part_two(data: ParsedData):
    return boot(data, 4)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
