import re

from modules import List
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return re.sub(r"!.", "", data)


def garbage(stream: ParsedData) -> List[str]:
    return List(re.findall(r"<([^>]*)>", stream))


def part_one(data: ParsedData):
    braces = List(re.sub(r"<[^>]*>", "", data)).filter(lambda c: c in "{}")
    depths = braces.map(lambda brace: 1 if brace == "{" else -1).accumulate()
    return (
        braces.zip(depths)
        .star_map(lambda brace, depth: depth if brace == "{" else 0)
        .sum()
    )


def part_two(data: ParsedData):
    return garbage(data).map(len).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
