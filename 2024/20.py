from modules import Grid, GridOrientation, List
from modules.advent_of_code import solve

ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    """The race track as an ordered list of positions from S to E."""
    grid = Grid.from_string(data)
    track = List([grid.search("S")])
    while grid[track.last()] != "E":
        track.append(
            List(grid.neighbors(track.last(), GridOrientation.Orthogonal))
            .star_filter(lambda cell, position: cell != "#")
            .star_map(lambda _, position: position)
            .find(lambda position: len(track) < 2 or position != track[-2])
        )

    return track


def cheats(track: ParsedData, max_cheat: int, min_saving: int) -> int:
    """Number of cheats of at most `max_cheat` steps saving at least `min_saving`."""
    index = {position: i for i, position in enumerate(track)}
    offsets = [
        (dx, dy)
        for dx in range(-max_cheat, max_cheat + 1)
        for dy in range(-max_cheat, max_cheat + 1)
        if abs(dx) + abs(dy) <= max_cheat
    ]
    return sum(
        1
        for (x, y), i in index.items()
        for dx, dy in offsets
        if index.get((x + dx, y + dy), -1) - i - abs(dx) - abs(dy) >= min_saving
    )


def part_one(data: ParsedData, picoseconds):
    return cheats(data, 2, picoseconds)


def part_two(data: ParsedData, picoseconds):
    return cheats(data, 20, picoseconds)


# Answers
# ==========================================================================
solve(part_one, parse, 100)
solve(part_two, parse, 100)
