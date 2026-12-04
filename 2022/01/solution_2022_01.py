from modules import List, blocks, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return blocks(data).map(ints).map(sum)


def part_one(data: ParsedData):
    return data.max()


def part_two(data: ParsedData):
    return data.largest(3).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
