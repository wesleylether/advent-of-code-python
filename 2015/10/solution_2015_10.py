from itertools import groupby

from modules import List
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def look_and_say(sequence: str) -> str:
    return "".join(f"{len(list(group))}{digit}" for digit, group in groupby(sequence))


def play(sequence: str, steps: int) -> str:
    return List(range(steps)).reduce(lambda current, _: look_and_say(current), sequence)


def part_one(data: ParsedData, steps):
    return len(play(data, steps))


def part_two(data: ParsedData, steps):
    return len(play(data, steps))


# Answers
# ==========================================================================
solve(part_one, parse, 40)
solve(part_two, parse, 50)
