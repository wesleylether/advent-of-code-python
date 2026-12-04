from itertools import count

from modules import List
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def pulled(drone: Intcode, x: int, y: int) -> bool:
    return drone.copy().run(x, y).last() == 1


def part_one(data: ParsedData):
    return (
        List(range(50))
        .cartesian(range(50))
        .star_count_if(lambda x, y: pulled(data, x, y))
    )


def part_two(data: ParsedData, size=100):
    # Follow the left edge of the beam down; the square fits as soon as its
    # top right corner (size - 1 up and to the right) is in the beam too.
    x = 0
    for y in count(size):
        while not pulled(data, x, y):
            x += 1
        if pulled(data, x + size - 1, y - size + 1):
            return x * 10_000 + y - size + 1


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
