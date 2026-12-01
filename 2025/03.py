from modules import List, digits, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(digits)


def max_joltage(bank: List[int], size: int) -> int:
    """Greedily pick the largest digit that still leaves room for the rest."""
    batteries, start = List(), 0
    for remaining in range(size, 0, -1):
        window = bank[start : len(bank) - remaining + 1]
        best = window.max()
        start += window.index(best) + 1
        batteries.append(best)

    return int(batteries.join())


def part_one(data: ParsedData):
    return data.map(lambda bank: max_joltage(bank, 2)).sum()


def part_two(data: ParsedData):
    return data.map(lambda bank: max_joltage(bank, 12)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
