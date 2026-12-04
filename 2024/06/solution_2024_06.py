from modules import Direction, Grid
from modules.advent_of_code import solve

ParsedData = tuple[Grid, tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    grid = Grid.from_string(data)
    return grid, grid.search("^")


def patrol(grid: Grid, start, obstacle=None) -> tuple[set[tuple[int, int]], bool]:
    """Positions the guard visits, and whether the guard ends up in a loop."""
    position, direction = start, Direction.Up
    seen = set()

    while (position, direction) not in seen:
        seen.add((position, direction))
        ahead = direction.move(position)
        if ahead not in grid:
            return {p for p, _ in seen}, False

        if grid[ahead] == "#" or ahead == obstacle:
            direction = direction.turn_right()
        else:
            position = ahead

    return {p for p, _ in seen}, True


def part_one(data: ParsedData):
    grid, start = data
    path, _ = patrol(grid, start)
    return len(path)


def part_two(data: ParsedData):
    grid, start = data
    path, _ = patrol(grid, start)
    return sum(patrol(grid, start, obstacle)[1] for obstacle in path - {start})


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
