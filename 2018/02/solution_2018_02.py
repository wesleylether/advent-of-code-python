from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def common_letters(a: str, b: str) -> str:
    return List(a).zip(b).star_filter(str.__eq__).map(lambda pair: pair[0]).join()


def part_one(data: ParsedData):
    counts = data.map(lambda box_id: List(box_id).counts().values()).map(set)
    return counts.count_if(lambda c: 2 in c) * counts.count_if(lambda c: 3 in c)


def part_two(data: ParsedData):
    return (
        data.combinations(2)
        .star_map(common_letters)
        .find(lambda common: len(common) == len(data[0]) - 1)
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
