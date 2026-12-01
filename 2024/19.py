from functools import cache

from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = tuple[tuple[str, ...], List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    patterns, designs = blocks(data)
    return tuple(patterns.split(", ")), lines(designs)


@cache
def arrangements(patterns: tuple[str, ...], design: str) -> int:
    if not design:
        return 1

    return (
        List(patterns)
        .filter(design.startswith)
        .map(lambda pattern: arrangements(patterns, design[len(pattern) :]))
        .sum()
    )


def part_one(data: ParsedData):
    patterns, designs = data
    return designs.count_if(lambda design: arrangements(patterns, design))


def part_two(data: ParsedData):
    patterns, designs = data
    return designs.map(lambda design: arrangements(patterns, design)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
