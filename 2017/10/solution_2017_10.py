from modules import ints
from modules.advent_of_code import solve
from year_modules.knot_hash import knot, knot_hash

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def part_one(data: ParsedData, size=256):
    first, second, *_ = knot(ints(data), size)
    return first * second


def part_two(data: ParsedData):
    return knot_hash(data)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
