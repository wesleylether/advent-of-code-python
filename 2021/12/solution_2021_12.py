from collections import defaultdict

from modules import lines
from modules.advent_of_code import solve

ParsedData = dict[str, list[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    caves = defaultdict(list)
    for a, b in lines(data).map(lambda line: line.split("-")):
        caves[a].append(b)
        caves[b].append(a)
    return dict(caves)


def paths(caves: ParsedData, cave: str, visited: frozenset, revisit: bool) -> int:
    """Paths from `cave` to the end; `revisit`: one small cave may be visited twice."""
    if cave == "end":
        return 1

    total = 0
    for target in caves[cave]:
        if target == "start":
            continue
        if target.isupper() or target not in visited:
            total += paths(caves, target, visited | {target}, revisit)
        elif revisit:
            total += paths(caves, target, visited, False)
    return total


def part_one(data: ParsedData):
    return paths(data, "start", frozenset(), revisit=False)


def part_two(data: ParsedData):
    return paths(data, "start", frozenset(), revisit=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
