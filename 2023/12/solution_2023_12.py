from functools import cache

from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[str, tuple[int, ...]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(str.split).map(lambda r: (r[0], tuple(ints(r[1]))))


@cache
def arrangements(springs: str, groups: tuple[int, ...]) -> int:
    if not groups:
        return 0 if "#" in springs else 1
    if len(springs) < sum(groups) + len(groups) - 1:
        return 0

    total = 0
    if springs[0] in ".?":
        total += arrangements(springs[1:], groups)
    size = groups[0]
    if "." not in springs[:size] and springs[size : size + 1] != "#":
        total += arrangements(springs[size + 1 :], groups[1:])
    return total


def part_one(data: ParsedData):
    return data.star_map(arrangements).sum()


def part_two(data: ParsedData):
    return data.star_map(
        lambda springs, groups: arrangements("?".join([springs] * 5), groups * 5)
    ).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
