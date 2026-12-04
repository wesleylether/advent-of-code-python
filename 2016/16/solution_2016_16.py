from modules import List
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def dragon(a: str) -> str:
    return a + "0" + a[::-1].translate(str.maketrans("01", "10"))


def fill(state: str, length: int) -> str:
    while len(state) < length:
        state = dragon(state)

    return state[:length]


def checksum(data: str) -> str:
    # Each checksum digit folds a chunk of 2^k bits: "1" when it holds an even number of ones.
    size = len(data) & -len(data)
    if size == 1:
        return data

    return (
        List(range(0, len(data), size))
        .map(lambda start: data[start : start + size].count("1") % 2)
        .map(lambda odd: "0" if odd else "1")
        .join()
    )


def part_one(data: ParsedData, length):
    return checksum(fill(data, length))


def part_two(data: ParsedData, length):
    return checksum(fill(data, length))


# Answers
# ==========================================================================
solve(part_one, parse, 272)
solve(part_two, parse, 35651584)
