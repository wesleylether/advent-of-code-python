from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(seat_id)


def seat_id(boarding_pass: str) -> int:
    """Row * 8 + column is the whole pass read as binary: B and R are ones."""
    return int(boarding_pass.translate(str.maketrans("FBLR", "0101")), 2)


def part_one(data: ParsedData):
    return data.max()


def part_two(data: ParsedData):
    # The only free seat between the first and the last taken one.
    return (set(range(data.min(), data.max())) - data.to_set()).pop()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
