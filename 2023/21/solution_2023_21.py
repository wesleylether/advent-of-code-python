from itertools import takewhile

from modules import Grid, List, bfs
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    garden = Grid.from_string(data)
    garden.overlap = True
    return garden


def reachable(garden: Grid, steps: int, infinite: bool = False) -> int:
    """Garden plots the elf can stand on after exactly `steps` steps."""

    def neighbors(position):
        x, y = position
        return [
            (x + dx, y + dy)
            for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))
            if (infinite or (x + dx, y + dy) in garden)
            and garden[x + dx, y + dy] != "#"
        ]

    distances = takewhile(
        lambda item: item[1] <= steps, bfs(garden.find("S"), neighbors)
    )
    return List(distances).count_if(lambda item: item[1] % 2 == steps % 2)


def part_one(data: ParsedData, steps: int = 64):
    return reachable(data, steps)


def part_two(data: ParsedData, steps: int = 26501365):
    # When the start row and column are clear, every `size` steps the elf reaches
    # a new ring of gardens: the count grows quadratically in the number of rings.
    size = data.width
    rings, rest = divmod(steps, size)
    x, y = data.find("S")
    clear = "#" not in data.rows()[y] + data.columns()[x]
    if rings < 3 or not clear:
        return reachable(data, steps, infinite=True)
    a, b, c = List(range(3)).map(lambda n: reachable(data, rest + n * size, True))
    return a + rings * (b - a) + rings * (rings - 1) // 2 * (c - 2 * b + a)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
