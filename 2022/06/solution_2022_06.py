from modules import List
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip())


def marker(signal: ParsedData, size: int) -> int:
    return signal.window(size).map(set).map(len).index(size) + size


def part_one(data: ParsedData):
    return marker(data, 4)


def part_two(data: ParsedData):
    return marker(data, 14)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
