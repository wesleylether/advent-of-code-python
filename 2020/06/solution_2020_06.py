from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = List[List[set[str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # Every group is a list of people, every person a set of answers.
    return blocks(data).map(lambda group: lines(group).map(set))


def part_one(data: ParsedData):
    return data.map(lambda group: len(set.union(*group))).sum()


def part_two(data: ParsedData):
    return data.map(lambda group: len(set.intersection(*group))).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
