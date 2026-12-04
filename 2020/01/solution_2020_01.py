from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def expense_report(entries: ParsedData, count: int) -> int:
    """The product of the `count` entries that sum to 2020."""
    return entries.combinations(count).find(lambda c: c.sum() == 2020).product()


def part_one(data: ParsedData):
    return expense_report(data, 2)


def part_two(data: ParsedData):
    return expense_report(data, 3)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
