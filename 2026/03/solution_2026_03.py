from modules import Grid, List
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def is_square(corners: set, left: tuple[int, int], right: tuple[int, int]) -> bool:
    (x1, y), (x2, _) = left, right
    size = x2 - x1
    return (x1, y + size) in corners and (x2, y + size) in corners


def part_one(data: ParsedData):
    corners = data.find_all("#")
    points = corners.to_set()
    return (
        List(corners.group_by(lambda pos: pos[1]).values())
        .map(lambda row: row.combinations(2))
        .chain()
        .star_count_if(lambda left, right: is_square(points, left, right))
    )


def is_diagonal(corners: set, a: tuple[int, int], b: tuple[int, int]) -> bool:
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    c = ((x1 + x2 - dy) / 2, (y1 + y2 + dx) / 2)
    d = ((x1 + x2 + dy) / 2, (y1 + y2 - dx) / 2)
    return c in corners and d in corners


def part_two(data: ParsedData):
    corners = data.find_all("#")
    points = corners.to_set()
    return (
        corners.combinations(2).star_count_if(lambda a, b: is_diagonal(points, a, b))
        // 2
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
