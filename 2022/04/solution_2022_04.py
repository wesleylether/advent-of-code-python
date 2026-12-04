from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: ints(line, signed=False))


def part_one(data: ParsedData):
    return data.star_count_if(
        lambda a, b, c, d: (a <= c and d <= b) or (c <= a and b <= d)
    )


def part_two(data: ParsedData):
    return data.star_count_if(lambda a, b, c, d: a <= d and c <= b)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
