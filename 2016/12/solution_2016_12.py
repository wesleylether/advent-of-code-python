from modules.advent_of_code import solve
from year_modules.assembunny import Assembunny

ParsedData = Assembunny


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Assembunny.from_string(data)


def part_one(data: ParsedData):
    return data.run()["a"]


def part_two(data: ParsedData):
    return data.run(c=1)["a"]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
