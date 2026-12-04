import json
from functools import cmp_to_key

from modules import List, lines
from modules.advent_of_code import solve

DIVIDERS = [[[2]], [[6]]]

ParsedData = List


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).filter(None).map(json.loads)


def compare(left, right) -> int:
    match left, right:
        case int(), int():
            return (left > right) - (left < right)
        case int(), list():
            return compare([left], right)
        case list(), int():
            return compare(left, [right])
    for a, b in zip(left, right):
        if result := compare(a, b):
            return result
    return compare(len(left), len(right))


def part_one(data: ParsedData):
    return (
        data.chunk(2)
        .enumerate_map(lambda i, pair: i + 1 if compare(*pair) < 0 else 0)
        .sum()
    )


def part_two(data: ParsedData):
    ordered = List([*data, *DIVIDERS]).sort(key=cmp_to_key(compare))
    return List(DIVIDERS).map(lambda divider: ordered.index(divider) + 1).product()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
