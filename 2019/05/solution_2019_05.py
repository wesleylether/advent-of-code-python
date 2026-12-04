from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data


def diagnostic(program: ParsedData, system: int) -> int:
    return Intcode.from_string(program).run(system).last()


def part_one(data: ParsedData):
    return diagnostic(data, 1)


def part_two(data: ParsedData):
    return diagnostic(data, 5)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
