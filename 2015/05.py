import re

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def is_nice(string: str) -> bool:
    return (
        len(re.findall(r"[aeiou]", string)) >= 3
        and re.search(r"(.)\1", string) is not None
        and re.search(r"ab|cd|pq|xy", string) is None
    )


def is_really_nice(string: str) -> bool:
    return (
        re.search(r"(..).*\1", string) is not None
        and re.search(r"(.).\1", string) is not None
    )


def part_one(data: ParsedData):
    return data.count_if(is_nice)


def part_two(data: ParsedData):
    return data.count_if(is_really_nice)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
