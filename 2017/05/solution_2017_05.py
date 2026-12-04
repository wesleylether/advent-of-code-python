from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def steps_to_exit(offsets: ParsedData, strange: bool) -> int:
    jumps, position, steps = list(offsets), 0, 0
    while 0 <= position < len(jumps):
        offset = jumps[position]
        jumps[position] += -1 if strange and offset >= 3 else 1
        position += offset
        steps += 1

    return steps


def part_one(data: ParsedData):
    return steps_to_exit(data, strange=False)


def part_two(data: ParsedData):
    return steps_to_exit(data, strange=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
