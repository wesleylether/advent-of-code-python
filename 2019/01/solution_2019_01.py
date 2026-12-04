from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def fuel(mass: int) -> int:
    return max(mass // 3 - 2, 0)


def total_fuel(mass: int) -> int:
    return fuel(mass) + total_fuel(fuel(mass)) if fuel(mass) else 0


def part_one(data: ParsedData):
    return data.map(fuel).sum()


def part_two(data: ParsedData):
    return data.map(total_fuel).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
