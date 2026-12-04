from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def even_division(row: List[int]) -> int:
    return (
        row.permutations(2)
        .star_filter(lambda a, b: a % b == 0)
        .star_map(int.__floordiv__)
        .first()
    )


def part_one(data: ParsedData):
    return data.map(lambda row: row.max() - row.min()).sum()


def part_two(data: ParsedData):
    return data.map(even_division).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
