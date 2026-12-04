from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def extrapolate(history: List[int]) -> int:
    if history.all(lambda value: value == 0):
        return 0
    return history.last() + extrapolate(history.diffs())


def part_one(data: ParsedData):
    return data.map(extrapolate).sum()


def part_two(data: ParsedData):
    return data.map(List.reverse).map(extrapolate).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
