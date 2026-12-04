import re

from modules import lines, nth_state
from modules.advent_of_code import solve

ParsedData = tuple[str, ...]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(lines(data))


def transpose(rows: ParsedData) -> ParsedData:
    return tuple("".join(column) for column in zip(*rows))


def roll_left(line: str) -> str:
    """Round rocks roll to the start of the line, up to the next cube rock."""
    return re.sub(r"[.O]+", lambda part: "".join(sorted(part[0], reverse=True)), line)


def tilt_north(rows: ParsedData) -> ParsedData:
    return transpose(tuple(map(roll_left, transpose(rows))))


def rotate_clockwise(rows: ParsedData) -> ParsedData:
    return transpose(rows[::-1])


def spin(rows: ParsedData) -> ParsedData:
    # Turning the platform clockwise brings west, then south and east, to the north.
    for _ in range(4):
        rows = rotate_clockwise(tilt_north(rows))
    return rows


def load(rows: ParsedData) -> int:
    return sum((len(rows) - y) * row.count("O") for y, row in enumerate(rows))


def part_one(data: ParsedData):
    return load(tilt_north(data))


def part_two(data: ParsedData):
    return load(nth_state(data, spin, 1_000_000_000))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
