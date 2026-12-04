from modules import List, ints, lines, manhattan
from modules.advent_of_code import solve

Position = tuple[int, int]
ParsedData = List[Position]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def bounds(coordinates: ParsedData) -> List[Position]:
    xs, ys = coordinates.transpose()
    return List(range(xs.min(), xs.max() + 1)).cartesian(range(ys.min(), ys.max() + 1))


def closest(coordinates: ParsedData, position: Position) -> Position | None:
    first, second = coordinates.smallest(2, key=lambda c: manhattan(c, position))
    if manhattan(first, position) == manhattan(second, position):
        return None
    return first


def part_one(data: ParsedData):
    xs, ys = data.transpose()
    owners = bounds(data).map(lambda position: (position, closest(data, position)))
    infinite = owners.star_filter(
        lambda p, _: p[0] in (xs.min(), xs.max()) or p[1] in (ys.min(), ys.max())
    ).map(lambda owner: owner[1])
    return (
        owners.map(lambda owner: owner[1])
        .filter(lambda c: c is not None and c not in infinite)
        .counts()
        .most_common(1)[0][1]
    )


def part_two(data: ParsedData, limit=10_000):
    return bounds(data).count_if(
        lambda position: data.map(lambda c: manhattan(c, position)).sum() < limit
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
