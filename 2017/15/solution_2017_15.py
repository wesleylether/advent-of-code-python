from itertools import islice
from typing import Iterator

from modules import ints
from modules.advent_of_code import solve

FACTORS = (16807, 48271)

ParsedData = tuple[int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(ints(data))


def generator(value: int, factor: int, multiple: int = 1) -> Iterator[int]:
    while True:
        value = value * factor % 2147483647
        if value % multiple == 0:
            yield value & 0xFFFF


def matches(a: Iterator[int], b: Iterator[int], pairs: int) -> int:
    return sum(x == y for x, y in islice(zip(a, b), pairs))


def part_one(data: ParsedData):
    a, b = data
    return matches(generator(a, FACTORS[0]), generator(b, FACTORS[1]), 40_000_000)


def part_two(data: ParsedData):
    a, b = data
    return matches(generator(a, FACTORS[0], 4), generator(b, FACTORS[1], 8), 5_000_000)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
