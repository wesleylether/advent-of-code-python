from modules import Grid, List
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def accessible(grid: Grid) -> List[tuple[int, int]]:
    return grid.find_all("@").filter(lambda roll: grid.adjacent(roll).count("@") < 4)


def part_one(data: ParsedData):
    return len(accessible(data))


def part_two(data: ParsedData):
    grid, removed = data.copy(), 0
    while rolls := accessible(grid):
        for roll in rolls:
            grid[roll] = "."
        removed += len(rolls)

    return removed


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
