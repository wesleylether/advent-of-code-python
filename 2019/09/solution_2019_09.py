from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def part_one(data: ParsedData):
    return data.copy().run(1).last()


def part_two(data: ParsedData):
    return data.copy().run(2).last()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
