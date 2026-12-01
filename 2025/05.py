from modules import List, blocks, ints, lines
from modules.advent_of_code import solve

ParsedData = tuple[List[tuple[int, int]], List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    ranges, ingredients = blocks(data)
    return (
        lines(ranges).map(lambda line: tuple(ints(line, signed=False))),
        ints(ingredients),
    )


def merge(ranges: List[tuple[int, int]]) -> List[tuple[int, int]]:
    def add(merged: List, current: tuple[int, int]) -> List:
        if merged and current[0] <= merged[-1][1] + 1:
            return merged[:-1] + [(merged[-1][0], max(merged[-1][1], current[1]))]

        return merged + [current]

    return ranges.sort().reduce(add, List())


def part_one(data: ParsedData):
    ranges, ingredients = data
    return ingredients.count_if(
        lambda ingredient: ranges.any(lambda r: r[0] <= ingredient <= r[1])
    )


def part_two(data: ParsedData):
    ranges, _ = data
    return merge(ranges).star_map(lambda start, end: end - start + 1).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
