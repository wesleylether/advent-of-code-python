from itertools import combinations

from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def fitting_combinations(containers: ParsedData, liters: int) -> List[int]:
    """Number of container combinations holding exactly `liters`, per container count."""
    return List(range(1, len(containers) + 1)).map(
        lambda size: sum(1 for c in combinations(containers, size) if sum(c) == liters)
    )


def part_one(data: ParsedData, liters):
    return fitting_combinations(data, liters).sum()


def part_two(data: ParsedData, liters):
    return fitting_combinations(data, liters).find(bool)


# Answers
# ==========================================================================
solve(part_one, parse, 150)
solve(part_two, parse, 150)
