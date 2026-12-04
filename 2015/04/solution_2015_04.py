from hashlib import md5
from itertools import count

from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def mine(secret: str, prefix: str) -> int:
    return next(
        number
        for number in count()
        if md5(f"{secret}{number}".encode()).hexdigest().startswith(prefix)
    )


def part_one(data: ParsedData):
    return mine(data, "00000")


def part_two(data: ParsedData):
    return mine(data, "000000")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
