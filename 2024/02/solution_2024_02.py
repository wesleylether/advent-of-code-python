from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def is_safe(levels: List[int]) -> bool:
    diffs = levels.diffs()
    return diffs.all(lambda d: 1 <= d <= 3) or diffs.all(lambda d: -3 <= d <= -1)


def is_safe_with_dampener(levels: List[int]) -> bool:
    return List(range(len(levels))).any(lambda i: is_safe(levels[:i] + levels[i + 1 :]))


def part_one(data: ParsedData):
    return data.count_if(is_safe)


def part_two(data: ParsedData):
    return data.count_if(is_safe_with_dampener)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
