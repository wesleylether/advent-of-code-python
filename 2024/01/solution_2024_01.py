from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).transpose().map(lambda column: column.sort())


def part_one(data: ParsedData):
    left, right = data
    return left.zip(right).star_map(lambda l, r: abs(l - r)).sum()


def part_two(data: ParsedData):
    left, right = data
    counts = right.counts()
    return left.map(lambda number: number * counts[number]).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
