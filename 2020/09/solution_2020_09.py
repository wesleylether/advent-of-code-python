from itertools import count

from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def first_invalid(numbers: ParsedData, preamble: int) -> int:
    """The first number that is not the sum of two of the `preamble` numbers before it."""
    return (
        numbers.window(preamble + 1)
        .find(lambda window: window.last() not in window[:-1].combinations(2).map(sum))
        .last()
    )


def contiguous_block(numbers: ParsedData, target: int) -> List[int]:
    """The first block of at least two numbers in a row that sums to `target`,
    trying the shortest blocks first."""
    return next(
        block
        for size in count(2)
        if (block := numbers.window(size).find(lambda w: w.sum() == target))
    )


def part_one(data: ParsedData, preamble=25):
    return first_invalid(data, preamble)


def part_two(data: ParsedData, preamble=25):
    block = contiguous_block(data, first_invalid(data, preamble))
    return block.min() + block.max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
