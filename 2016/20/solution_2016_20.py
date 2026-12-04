from modules import List, ints, lines, merge_ranges
from modules.advent_of_code import solve

ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return merge_ranges(lines(data).map(lambda line: tuple(ints(line, signed=False))))


def part_one(data: ParsedData):
    return 0 if data[0][0] > 0 else data[0][1] + 1


def part_two(data: ParsedData, highest):
    blocked = data.star_map(lambda start, end: min(end, highest) - start + 1).sum()
    return highest + 1 - blocked


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse, 4294967295)
