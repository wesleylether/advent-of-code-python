from string import ascii_letters

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def priority(groups: List[str]) -> int:
    (common,) = set.intersection(*groups.map(set))
    return ascii_letters.index(common) + 1


def part_one(data: ParsedData):
    return (
        data.map(lambda r: List([r[: len(r) // 2], r[len(r) // 2 :]]))
        .map(priority)
        .sum()
    )


def part_two(data: ParsedData):
    return data.chunk(3).map(priority).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
