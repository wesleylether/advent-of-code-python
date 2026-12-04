import json

from modules import List
from modules.advent_of_code import solve

ParsedData = dict | list


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return json.loads(data)


def total(value, ignore: str | None = None) -> int:
    match value:
        case dict() if ignore is not None and ignore in value.values():
            return 0
        case dict():
            return List(value.values()).map(lambda item: total(item, ignore)).sum()
        case list():
            return List(value).map(lambda item: total(item, ignore)).sum()
        case int():
            return value
        case _:
            return 0


def part_one(data: ParsedData):
    return total(data)


def part_two(data: ParsedData):
    return total(data, ignore="red")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
