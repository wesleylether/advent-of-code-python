from itertools import count

from modules import Grid
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def step(seafloor: dict, herd: str, width: int, height: int) -> bool:
    """Move one herd (in place); returns whether any sea cucumber moved."""
    dx, dy = (1, 0) if herd == ">" else (0, 1)
    moving = [
        (x, y)
        for (x, y), value in seafloor.items()
        if value == herd and seafloor[(x + dx) % width, (y + dy) % height] == "."
    ]
    for x, y in moving:
        seafloor[x, y] = "."
        seafloor[(x + dx) % width, (y + dy) % height] = herd
    return bool(moving)


def part_one(data: ParsedData):
    seafloor = {position: value for value, position in data}
    for turn in count(1):
        east = step(seafloor, ">", data.width, data.height)
        south = step(seafloor, "v", data.width, data.height)
        if not (east or south):
            return turn


# Answers
# ==========================================================================
solve(part_one, parse)
