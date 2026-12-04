from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: List(line.split()))


def is_valid(words: List[str]) -> bool:
    return len(words) == len(words.unique())


def part_one(data: ParsedData):
    return data.count_if(is_valid)


def part_two(data: ParsedData):
    return data.map(lambda words: words.map(sorted).map("".join)).count_if(is_valid)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
