from modules import List, digits
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return digits(data)


def captcha(digits: ParsedData, offset: int) -> int:
    return digits.enumerate_map(
        lambda i, digit: digit if digit == digits[(i + offset) % len(digits)] else 0
    ).sum()


def part_one(data: ParsedData):
    return captcha(data, 1)


def part_two(data: ParsedData):
    return captcha(data, len(data) // 2)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
