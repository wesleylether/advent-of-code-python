from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(int)


def part_one(data: ParsedData):
    return data.most_common(3).product()


def part_two(data: ParsedData):
    return data.least_common(3).product()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
