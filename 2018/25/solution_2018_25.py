from modules import List, bfs, ints, lines, manhattan
from modules.advent_of_code import solve

ParsedData = List[tuple[int, ...]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def part_one(data: ParsedData):
    near = {
        point: data.filter(lambda other: manhattan(point, other) <= 3) for point in data
    }
    constellations = data.map(
        lambda point: frozenset(p for p, _ in bfs(point, near.get))
    )
    return constellations.unique().length()


# Answers
# ==========================================================================
solve(part_one, parse)
