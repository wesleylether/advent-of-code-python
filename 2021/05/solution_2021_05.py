from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def points(line: List[int]) -> List[tuple[int, int]]:
    x1, y1, x2, y2 = line
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    steps = max(abs(x2 - x1), abs(y2 - y1))
    return List(range(steps + 1)).map(lambda i: (x1 + i * dx, y1 + i * dy))


def overlaps(vents: ParsedData) -> int:
    covered = vents.map(points).chain().counts()
    return List(covered.values()).count_if(lambda count: count > 1)


def part_one(data: ParsedData):
    return overlaps(data.filter(lambda line: line[0] == line[2] or line[1] == line[3]))


def part_two(data: ParsedData):
    return overlaps(data)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
