import operator
import re

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[dict[str, int]]

MFCSAM = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

RANGES = {
    "cats": operator.gt,
    "trees": operator.gt,
    "pomeranians": operator.lt,
    "goldfish": operator.lt,
}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: {
            name: int(value) for name, value in re.findall(r"(\w+): (\d+)", line)
        }
    )


def find_sue(sues: ParsedData, matches) -> int:
    return (
        sues.map(lambda sue: List(sue.items()).star_map(matches).all()).index(True) + 1
    )


def part_one(data: ParsedData):
    return find_sue(data, lambda name, value: value == MFCSAM[name])


def part_two(data: ParsedData):
    return find_sue(
        data,
        lambda name, value: RANGES.get(name, operator.eq)(value, MFCSAM[name]),
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
