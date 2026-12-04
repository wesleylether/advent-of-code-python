from modules import List
from modules.advent_of_code import solve

ParsedData = int


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return int(data)


def part_one(data: ParsedData):
    buffer, position = List([0]), 0
    for value in range(1, 2018):
        position = (position + data) % value + 1
        buffer.insert(position, value)

    return buffer[position + 1]


def part_two(data: ParsedData, insertions=50_000_000):
    # 0 stays at index 0, so only track what is inserted at index 1. Between two
    # wrap-arounds every insertion lands step + 1 further on, so skip those.
    position, value, after_zero = 0, 1, 0
    while value <= insertions:
        position = (position + data) % value + 1
        if position == 1:
            after_zero = value
        skip = (value - position) // data
        position += skip * (data + 1)
        value += skip + 1

    return after_zero


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
