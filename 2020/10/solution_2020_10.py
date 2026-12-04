from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # The outlet (0), every adapter in order, and the device (3 above the highest).
    adapters = ints(data).sort()
    return List([0, *adapters, adapters.last() + 3])


def add_adapter(ways: dict[int, int], adapter: int) -> dict[int, int]:
    """The ways to reach an adapter are the ways to reach the three joltages below it."""
    return ways | {adapter: sum(ways.get(adapter - step, 0) for step in (1, 2, 3))}


def part_one(data: ParsedData):
    differences = data.diffs()
    return differences.count(1) * differences.count(3)


def part_two(data: ParsedData):
    return data[1:].reduce(add_adapter, {0: 1})[data.last()]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
