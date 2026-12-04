from itertools import count

from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def caught(depth: int, size: int, delay: int = 0) -> bool:
    return (depth + delay) % (2 * (size - 1)) == 0


def part_one(data: ParsedData):
    return data.star_filter(caught).star_map(lambda depth, size: depth * size).sum()


def part_two(data: ParsedData):
    shortest_first = data.sort(key=lambda layer: layer[1])
    return next(
        delay
        for delay in count()
        if shortest_first.none(lambda layer: caught(*layer, delay))
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
