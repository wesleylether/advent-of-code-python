from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda sides: sides.sort())


def wrapping_paper(sides: List[int]) -> int:
    areas = sides.combinations(2).map(List.product)
    return 2 * areas.sum() + areas.min()


def ribbon(sides: List[int]) -> int:
    return 2 * sides[:2].sum() + sides.product()


def part_one(data: ParsedData):
    return data.map(wrapping_paper).sum()


def part_two(data: ParsedData):
    return data.map(ribbon).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
