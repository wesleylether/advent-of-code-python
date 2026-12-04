from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    low, high = ints(data, signed=False)
    return (
        List(range(low, high + 1)).map(str).filter(lambda p: List(p).sort() == List(p))
    )


def group_sizes(password: str) -> List[int]:
    return List(password).group_runs().map(len)


def part_one(data: ParsedData):
    return data.count_if(lambda password: group_sizes(password).any(lambda n: n >= 2))


def part_two(data: ParsedData):
    return data.count_if(lambda password: 2 in group_sizes(password))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
