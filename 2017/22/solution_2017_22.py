from modules import Direction, Grid
from modules.advent_of_code import solve

ParsedData = Grid

# How a node changes, and how the carrier turns on it.
EVOLVED = {".": "W", "W": "#", "#": "F", "F": "."}
SIMPLE = {".": "#", "#": "."}
TURNS = {
    ".": Direction.turn_left,
    "W": lambda direction: direction,
    "#": Direction.turn_right,
    "F": Direction.opposite,
}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def infections(grid: Grid, bursts: int, change: dict[str, str]) -> int:
    nodes = {position: value for value, position in grid}
    position, direction = (grid.width // 2, grid.height // 2), Direction.Up
    infected = 0
    for _ in range(bursts):
        node = nodes.get(position, ".")
        direction = TURNS[node](direction)
        nodes[position] = change[node]
        infected += nodes[position] == "#"
        position = direction.move(position)

    return infected


def part_one(data: ParsedData, bursts=10_000):
    return infections(data, bursts, SIMPLE)


def part_two(data: ParsedData, bursts=10_000_000):
    return infections(data, bursts, EVOLVED)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
