from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(List).transpose()


def part_one(data: ParsedData):
    return data.map(lambda column: column.most_common(1)[0]).join()


def part_two(data: ParsedData):
    return data.map(lambda column: column.least_common(1)[0]).join()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
