from itertools import count

from modules import Grid, GridValueType
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data, GridValueType.Int)


def step(octopuses: Grid) -> int:
    """Advance one step (in place); returns the number of flashes."""
    flashing = []
    for energy, position in octopuses:
        octopuses[position] = energy + 1
        if energy + 1 == 10:
            flashing.append(position)

    flashed = set(flashing)
    while flashing:
        for energy, neighbor in octopuses.neighbors(flashing.pop()):
            octopuses[neighbor] = energy + 1
            if energy + 1 == 10 and neighbor not in flashed:
                flashed.add(neighbor)
                flashing.append(neighbor)

    for position in flashed:
        octopuses[position] = 0
    return len(flashed)


def part_one(data: ParsedData):
    octopuses = data.copy()
    return sum(step(octopuses) for _ in range(100))


def part_two(data: ParsedData):
    octopuses = data.copy()
    size = octopuses.width * octopuses.height
    return next(turn for turn in count(1) if step(octopuses) == size)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
