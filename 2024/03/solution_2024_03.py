import re

from modules import List
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data


def multiply(memory: str) -> int:
    return (
        List(re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", memory))
        .star_map(lambda a, b: int(a) * int(b))
        .sum()
    )


def part_one(data: ParsedData):
    return multiply(data)


def part_two(data: ParsedData):
    return multiply(re.sub(r"don't\(\).*?(do\(\)|$)", "", data, flags=re.DOTALL))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
