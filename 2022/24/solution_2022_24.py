from math import lcm

from modules import Direction, Grid, bfs
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def crossing(valley: Grid, trips: int) -> int:
    """Minutes to walk from start to goal and back again, `trips` times in total."""
    width, height = valley.width - 2, valley.height - 2
    blizzards = [
        (x - 1, y - 1, Direction.from_arrow(cell))
        for cell, (x, y) in valley
        if cell in "^>v<"
    ]
    period = lcm(width, height)
    # Which inner positions a blizzard takes at every minute of the period.
    blocked = []
    for minute in range(period):
        taken = {
            ((x + d.dx * minute) % width, (y + d.dy * minute) % height)
            for x, y, d in blizzards
        }
        blocked.append(taken)

    start, goal = (0, -1), (width - 1, height)

    def neighbors(state):
        (x, y), minute = state
        later = (minute + 1) % period
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            target = (x + dx, y + dy)
            inside = 0 <= target[0] < width and 0 <= target[1] < height
            if (inside and target not in blocked[later]) or target in (start, goal):
                yield target, later

    minutes = 0
    for trip in range(trips):
        source, destination = (start, goal) if trip % 2 == 0 else (goal, start)
        minutes += next(
            distance
            for (position, _), distance in bfs((source, minutes % period), neighbors)
            if position == destination
        )
    return minutes


def part_one(data: ParsedData):
    return crossing(data, 1)


def part_two(data: ParsedData):
    return crossing(data, 3)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
