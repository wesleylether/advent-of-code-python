from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data, signed=False).chunk(2)


def is_repeated_twice(number: int) -> bool:
    digits = str(number)
    middle = len(digits) // 2
    return len(digits) % 2 == 0 and digits[:middle] == digits[middle:]


def is_repeated(number: int) -> bool:
    digits = str(number)
    return digits in (digits + digits)[1:-1]


def invalid_ids(ranges: ParsedData, is_invalid) -> int:
    return ranges.star_map(
        lambda first, last: List(range(first, last + 1)).filter(is_invalid).sum()
    ).sum()


def part_one(data: ParsedData):
    return invalid_ids(data, is_repeated_twice)


def part_two(data: ParsedData):
    return invalid_ids(data, is_repeated)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
