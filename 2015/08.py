from ast import literal_eval

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def encode(string: str) -> str:
    return '"' + string.replace("\\", "\\\\").replace('"', '\\"') + '"'


def part_one(data: ParsedData):
    return data.map(lambda string: len(string) - len(literal_eval(string))).sum()


def part_two(data: ParsedData):
    return data.map(lambda string: len(encode(string)) - len(string)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
