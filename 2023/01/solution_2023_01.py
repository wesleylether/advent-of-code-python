import re

from modules import List, lines
from modules.advent_of_code import solve

WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def value(match: str) -> int:
    return int(match) if match.isdigit() else WORDS.index(match) + 1


def calibration(line: str, pattern: str) -> int:
    # A lookahead finds overlapping matches like "twone".
    found = List(re.findall(f"(?=({pattern}))", line))
    return value(found.first()) * 10 + value(found.last())


def part_one(data: ParsedData):
    return data.map(lambda line: calibration(line, r"\d")).sum()


def part_two(data: ParsedData):
    return data.map(lambda line: calibration(line, r"\d|" + "|".join(WORDS))).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
