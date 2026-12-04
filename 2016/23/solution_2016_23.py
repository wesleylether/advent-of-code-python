from modules.advent_of_code import solve
from year_modules.assembunny import Assembunny

ParsedData = Assembunny


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Assembunny.from_string(data)


def part_one(data: ParsedData, eggs):
    return data.run(a=eggs)["a"]


def part_two(data: ParsedData, eggs):
    return data.run(a=eggs)["a"]


# Answers
# ==========================================================================
solve(part_one, parse, 7)
solve(part_two, parse, 12)
