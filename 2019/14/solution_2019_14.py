from collections import defaultdict
from math import ceil

from modules import lines
from modules.advent_of_code import solve

# Every chemical with the amount one reaction makes and what it needs.
ParsedData = dict[str, tuple[int, list[tuple[int, str]]]]
ORE = 1_000_000_000_000


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def amounts(text: str) -> list[tuple[int, str]]:
        return [(int(n), name) for n, name in map(str.split, text.split(", "))]

    reactions = {}
    for line in lines(data):
        inputs, output = line.split(" => ")
        [(amount, chemical)] = amounts(output)
        reactions[chemical] = amount, amounts(inputs)

    return reactions


def ore_for(reactions: ParsedData, fuel: int) -> int:
    need, leftover = defaultdict(int, FUEL=fuel), defaultdict(int)
    while chemical := next((c for c, n in need.items() if n > 0 and c != "ORE"), None):
        amount = need.pop(chemical) - leftover.pop(chemical, 0)
        made, inputs = reactions[chemical]
        times = ceil(max(amount, 0) / made)
        leftover[chemical] = times * made - amount
        for n, name in inputs:
            need[name] += n * times

    return need["ORE"]


def part_one(data: ParsedData):
    return ore_for(data, 1)


def part_two(data: ParsedData):
    low, high = 1, ORE
    while low < high:
        middle = (low + high + 1) // 2
        low, high = (
            (middle, high) if ore_for(data, middle) <= ORE else (low, middle - 1)
        )
    return low


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
