from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def is_triangle(sides: List[int]) -> bool:
    a, b, c = sorted(sides)
    return a + b > c


def part_one(data: ParsedData):
    return data.count_if(is_triangle)


def part_two(data: ParsedData):
    print(data.chunk(3))
    dd(data.chunk(3).map(List.transpose))
    return data.chunk(3).map(List.transpose).chain().count_if(is_triangle)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
