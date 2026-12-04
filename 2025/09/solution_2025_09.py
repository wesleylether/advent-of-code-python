from modules import List, ints, lines
from modules.advent_of_code import solve

Tile = tuple[int, int]
ParsedData = List[Tile]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def area(a: Tile, b: Tile) -> int:
    return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)


def rectangles(tiles: ParsedData) -> List[tuple[Tile, Tile]]:
    """Every rectangle with two red tiles in opposite corners, largest first."""
    return (
        tiles.combinations(2)
        .star_filter(lambda a, b: a[0] != b[0] and a[1] != b[1])
        .sort(key=lambda corners: area(*corners), reverse=True)
    )


def edges(tiles: ParsedData) -> List[tuple[Tile, Tile]]:
    return (tiles + tiles[:1]).pairs()


def crosses_interior(edge: tuple[Tile, Tile], low: Tile, high: Tile) -> bool:
    """Whether an axis-aligned polygon edge passes through the open rectangle."""
    (x1, y1), (x2, y2) = edge
    return (
        min(x1, x2) < high[0]
        and max(x1, x2) > low[0]
        and min(y1, y2) < high[1]
        and max(y1, y2) > low[1]
    )


def contains(polygon: List[tuple[Tile, Tile]], x: float, y: float) -> bool:
    """Ray casting to the right for a point that is not on the boundary."""
    crossings = polygon.star_count_if(
        lambda a, b: a[0] == b[0] and a[0] > x and min(a[1], b[1]) < y < max(a[1], b[1])
    )
    return crossings % 2 == 1


def is_inside(polygon: List[tuple[Tile, Tile]], a: Tile, b: Tile) -> bool:
    low = (min(a[0], b[0]), min(a[1], b[1]))
    high = (max(a[0], b[0]), max(a[1], b[1]))
    return polygon.none(lambda edge: crosses_interior(edge, low, high)) and contains(
        polygon, (low[0] + high[0]) / 2, (low[1] + high[1]) / 2
    )


def part_one(data: ParsedData):
    return rectangles(data).star_map(area).first(0)


def part_two(data: ParsedData):
    polygon = edges(data)
    return (
        rectangles(data)
        .star_filter(lambda a, b: is_inside(polygon, a, b))
        .star_map(area)
        .first(0)
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
