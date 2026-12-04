from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def colors(part: str) -> int:
    return List(part).filter(lambda c: c != "?").unique().length()


def repeats_every(barcode: str, length: int) -> bool:
    return List(range(length)).all(lambda i: colors(barcode[i::length]) <= 1)


def instructions(barcode: str) -> int:
    return List(range(1, len(barcode) + 1)).find(
        lambda length: repeats_every(barcode, length)
    )


def part_one(data: ParsedData):
    return data.map(instructions).sum()


def part_two(data: ParsedData):
    return instructions(data.join(""))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
