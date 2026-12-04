from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[int, int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda d: (d[0], d[1], d[3]))


def align(state: tuple[int, int], disc: tuple[int, int, int]) -> tuple[int, int]:
    time, step = state
    number, positions, start = disc
    while (start + time + number) % positions:
        time += step

    return time, step * positions


def first_time(discs: ParsedData) -> int:
    return discs.reduce(align, (0, 1))[0]


def part_one(data: ParsedData):
    return first_time(data)


def part_two(data: ParsedData):
    return first_time(data + [(len(data) + 1, 11, 0)])


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
