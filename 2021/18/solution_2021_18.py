import json
from functools import reduce
from math import ceil, floor

from modules import List, lines
from modules.advent_of_code import solve

# A snailfish number as a flat list of [value, depth].
Number = list[list[int]]
ParsedData = List[Number]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def flatten(pair, depth=0) -> Number:
        if isinstance(pair, int):
            return [[pair, depth]]
        return flatten(pair[0], depth + 1) + flatten(pair[1], depth + 1)

    return lines(data).map(json.loads).map(flatten)


def explode(number: Number) -> bool:
    for i, (value, depth) in enumerate(number):
        if depth > 4:
            right = number[i + 1][0]
            if i > 0:
                number[i - 1][0] += value
            if i + 2 < len(number):
                number[i + 2][0] += right
            number[i : i + 2] = [[0, depth - 1]]
            return True
    return False


def split(number: Number) -> bool:
    for i, (value, depth) in enumerate(number):
        if value >= 10:
            number[i : i + 1] = [
                [floor(value / 2), depth + 1],
                [ceil(value / 2), depth + 1],
            ]
            return True
    return False


def add(a: Number, b: Number) -> Number:
    number = [[value, depth + 1] for value, depth in a + b]
    while explode(number) or split(number):
        pass
    return number


def magnitude(number: Number) -> int:
    # Repeatedly combine the deepest pair until one value is left.
    number = [list(item) for item in number]
    while len(number) > 1:
        deepest = max(depth for _, depth in number)
        i = next(i for i, (_, depth) in enumerate(number) if depth == deepest)
        number[i : i + 2] = [[3 * number[i][0] + 2 * number[i + 1][0], deepest - 1]]
    return number[0][0]


def part_one(data: ParsedData):
    return magnitude(reduce(add, data))


def part_two(data: ParsedData):
    return data.permutations(2).star_map(lambda a, b: magnitude(add(a, b))).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
