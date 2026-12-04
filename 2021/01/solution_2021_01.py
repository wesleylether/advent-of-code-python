from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def increases(depths: ParsedData) -> int:
    return depths.diffs().count_if(lambda d: d > 0)


def part_one(data: ParsedData):
    return increases(data)


def part_two(data: ParsedData):
    return increases(data.window(3).map(sum))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
