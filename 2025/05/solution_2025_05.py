from modules import List, blocks, ints, lines, merge_ranges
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


def part_one(data: ParsedData):
    ranges, ingredients = data
    return ingredients.count_if(
        lambda ingredient: ranges.any(lambda r: r[0] <= ingredient <= r[1])
    )


def part_two(data: ParsedData):
    ranges, _ = data
    return merge_ranges(ranges).star_map(lambda start, end: end - start + 1).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
