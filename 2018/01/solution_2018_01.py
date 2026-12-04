from itertools import accumulate, cycle

from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def part_one(data: ParsedData):
    return data.sum()


def part_two(data: ParsedData):
    seen = {0}
    return next(
        frequency
        for frequency in accumulate(cycle(data))
        if frequency in seen or seen.add(frequency)
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
