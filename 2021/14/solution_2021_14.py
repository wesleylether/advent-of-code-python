from collections import Counter

from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = tuple[str, dict[str, str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    template, rules = blocks(data)
    return template, lines(rules).map(lambda line: line.split(" -> ")).to_dict()


def step(rules: dict[str, str], pairs: Counter) -> Counter:
    result = Counter()
    for pair, count in pairs.items():
        inserted = rules[pair]
        result[pair[0] + inserted] += count
        result[inserted + pair[1]] += count
    return result


def difference(data: ParsedData, steps: int) -> int:
    # Only count the pairs; every element is the first of a pair, except the last one.
    template, rules = data
    pairs = List(template).pairs().map("".join).counts()
    pairs = List(range(steps)).reduce(lambda p, _: step(rules, p), pairs)
    elements = Counter(template[-1])
    for pair, count in pairs.items():
        elements[pair[0]] += count
    return max(elements.values()) - min(elements.values())


def part_one(data: ParsedData):
    return difference(data, 10)


def part_two(data: ParsedData):
    return difference(data, 40)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
