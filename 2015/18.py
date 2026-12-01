from modules import Grid, List
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def corners(grid: Grid) -> set[tuple[int, int]]:
    return {
        (0, 0),
        (0, grid.height - 1),
        (grid.width - 1, 0),
        (grid.width - 1, grid.height - 1),
    }


def step(grid: Grid, stuck: set[tuple[int, int]]) -> Grid:
    new_grid = Grid(grid.width, grid.height, ".")
    for light, position in grid:
        on = grid.adjacent(position).count("#")
        if position in stuck or on == 3 or (light == "#" and on == 2):
            new_grid[position] = "#"

    return new_grid


def animate(grid: Grid, steps: int, stuck: set[tuple[int, int]]) -> int:
    grid = grid.copy()
    for position in stuck:
        grid[position] = "#"

    return List(range(steps)).reduce(lambda g, _: step(g, stuck), grid).count_value("#")


def part_one(data: ParsedData, steps):
    return animate(data, steps, set())


def part_two(data: ParsedData, steps):
    return animate(data, steps, corners(data))


# Answers
# ==========================================================================
solve(part_one, parse, steps=100)
solve(part_two, parse, steps=100)
