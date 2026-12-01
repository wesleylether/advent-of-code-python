from modules import List, integer_distribution, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def cookies(ingredients: ParsedData) -> List[List[int]]:
    """Total of every property (capacity, ..., calories) for each recipe."""
    return List(integer_distribution(100, len(ingredients))).map(
        lambda amounts: ingredients.zip(amounts)
        .star_map(lambda properties, amount: properties.map(lambda p: p * amount))
        .transpose()
        .map(List.sum)
    )


def score(cookie: List[int]) -> int:
    return cookie[:4].map(lambda total: max(total, 0)).product()


def part_one(data: ParsedData):
    return cookies(data).map(score).max(default=0)


def part_two(data: ParsedData):
    return cookies(data).filter(lambda c: c[4] == 500).map(score).max(default=0)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
