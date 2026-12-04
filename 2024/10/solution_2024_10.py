from modules import Grid, GridOrientation, GridValueType, List
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data, GridValueType.Int)


def trail_ends(grid: Grid, position) -> List[tuple[int, int]]:
    """Every summit (height 9) reachable from `position`, once per distinct trail."""
    height = grid[position]
    if height == 9:
        return List([position])

    return (
        List(grid.neighbors(position, GridOrientation.Orthogonal))
        .star_filter(lambda value, _: value == height + 1)
        .star_map(lambda _, neighbor: trail_ends(grid, neighbor))
        .flatten()
    )


def part_one(data: ParsedData):
    return (
        data.find_all(0).map(lambda start: len(trail_ends(data, start).to_set())).sum()
    )


def part_two(data: ParsedData):
    return data.find_all(0).map(lambda start: len(trail_ends(data, start))).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
