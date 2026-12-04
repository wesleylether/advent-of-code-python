from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def cheapest(crabs: ParsedData, cost) -> int:
    positions = List(range(crabs.min(), crabs.max() + 1))
    return positions.map(lambda p: crabs.map(lambda c: cost(abs(c - p))).sum()).min()


def part_one(data: ParsedData):
    return cheapest(data, lambda distance: distance)


def part_two(data: ParsedData):
    return cheapest(data, lambda distance: distance * (distance + 1) // 2)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
