from math import isqrt

from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def ways_to_win(time: int, record: int) -> int:
    # Holding h ms goes h * (time - h) far: count the h where that beats the record.
    root = isqrt(time * time - 4 * record)
    low = (time - root) // 2
    while low * (time - low) <= record:
        low += 1
    return time - 2 * low + 1


def part_one(data: ParsedData):
    times, records = data.map(ints)
    return times.zip(records).star_map(ways_to_win).product()


def part_two(data: ParsedData):
    time, record = data.map(lambda line: int(line.split(":")[1].replace(" ", "")))
    return ways_to_win(time, record)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
