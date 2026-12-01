import numpy as np

from modules.advent_of_code import solve

ParsedData = int


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return int(data)


def first_house(target: int, presents: int, max_visits: int | None = None) -> int:
    houses = np.zeros(target // presents, dtype=np.int64)
    for elf in range(1, len(houses)):
        last = None if max_visits is None else elf * (max_visits + 1)
        houses[elf:last:elf] += elf * presents

    return int(np.argmax(houses >= target))


def part_one(data: ParsedData):
    return first_house(data, 10)


def part_two(data: ParsedData):
    return first_house(data, 11, max_visits=50)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
