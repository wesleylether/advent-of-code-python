from typing import Iterator

from modules import List, ints, lines
from modules.advent_of_code import solve

Component = tuple[int, int]
ParsedData = List[Component]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def bridges(
    components: tuple[Component, ...], port: int = 0
) -> Iterator[tuple[int, int]]:
    """`(length, strength)` of every bridge that starts at `port`."""
    yield 0, 0
    for index, (a, b) in enumerate(components):
        if port in (a, b):
            rest = components[:index] + components[index + 1 :]
            for length, strength in bridges(rest, b if a == port else a):
                yield length + 1, strength + a + b


def part_one(data: ParsedData):
    return List(bridges(tuple(data))).map(lambda bridge: bridge[1]).max()


def part_two(data: ParsedData):
    return List(bridges(tuple(data))).max()[1]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
