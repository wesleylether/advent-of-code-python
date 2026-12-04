from modules import List
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def safe_tiles(first_row: str, rows: int) -> int:
    # A row is a bitmask of traps; a tile is a trap when exactly one of its
    # left and right neighbours is a trap.
    width = len(first_row)
    mask = (1 << width) - 1
    start = int(first_row.replace(".", "0").replace("^", "1"), 2)
    return (
        List(range(rows - 1))
        .accumulate(lambda row, _: ((row << 1) ^ (row >> 1)) & mask, start)
        .map(lambda row: width - row.bit_count())
        .sum()
    )


def part_one(data: ParsedData, rows):
    return safe_tiles(data, rows)


def part_two(data: ParsedData, rows):
    return safe_tiles(data, rows)


# Answers
# ==========================================================================
solve(part_one, parse, 40)
solve(part_two, parse, 400000)
