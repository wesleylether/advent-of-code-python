from modules import List
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip()).map(lambda char: 1 if char == "(" else -1)


def part_one(data: ParsedData):
    return data.sum()


def part_two(data: ParsedData):
    return data.accumulate().index(-1) + 1


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
