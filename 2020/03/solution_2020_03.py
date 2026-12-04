from modules import Grid, List
from modules.advent_of_code import solve

SLOPES = List([(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)])

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # The pattern repeats to the right: let the grid wrap around.
    grid = Grid.from_string(data)
    grid.overlap = True
    return grid


def trees(area: Grid, right: int, down: int) -> int:
    return List(range(0, area.height, down)).count_if(
        lambda y: area[y // down * right, y] == "#"
    )


def part_one(data: ParsedData):
    return trees(data, 3, 1)


def part_two(data: ParsedData):
    return SLOPES.star_map(lambda right, down: trees(data, right, down)).product()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
