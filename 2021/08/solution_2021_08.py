from modules import List, lines
from modules.advent_of_code import solve

# The segments of every digit on a working display.
DIGITS = [
    "abcefg",
    "cf",
    "acdeg",
    "acdfg",
    "bcdf",
    "abdfg",
    "abdefg",
    "acf",
    "abcdefg",
    "abcdfg",
]

ParsedData = List[tuple[List[str], List[str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: tuple(List(part.split()) for part in line.split(" | "))
    )


def signature(patterns: List[str], segment: str) -> tuple[int, ...]:
    """A segment is known by the sizes of the digits it is part of."""
    return tuple(sorted(len(p) for p in patterns if segment in p))


# Every digit as the sorted signatures of its segments: unique for each digit.
KEYS = {
    tuple(sorted(signature(List(DIGITS), s) for s in digit)): value
    for value, digit in enumerate(DIGITS)
}


def decode(patterns: List[str], output: List[str]) -> int:
    return int(
        output.map(
            lambda digit: KEYS[tuple(sorted(signature(patterns, s) for s in digit))]
        ).join()
    )


def part_one(data: ParsedData):
    return data.map(
        lambda entry: entry[1].count_if(lambda d: len(d) in (2, 3, 4, 7))
    ).sum()


def part_two(data: ParsedData):
    return data.star_map(decode).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
