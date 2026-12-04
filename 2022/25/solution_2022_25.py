from modules import List, lines
from modules.advent_of_code import solve

DIGITS = {"=": -2, "-": -1, "0": 0, "1": 1, "2": 2}

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def to_decimal(snafu: str) -> int:
    return List(snafu).reduce(lambda total, digit: total * 5 + DIGITS[digit], 0)


def to_snafu(number: int) -> str:
    digits = ""
    while number:
        number, rest = divmod(number + 2, 5)
        digits = "=-012"[rest] + digits
    return digits or "0"


def part_one(data: ParsedData):
    return to_snafu(data.map(to_decimal).sum())


# Answers
# ==========================================================================
solve(part_one, parse)
