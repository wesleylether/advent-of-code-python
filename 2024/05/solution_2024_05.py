from functools import cmp_to_key

from modules import List, blocks, ints, lines
from modules.advent_of_code import solve

ParsedData = tuple[set[tuple[int, int]], List[List[int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rules, updates = blocks(data)
    return lines(rules).map(ints).map(tuple).to_set(), lines(updates).map(ints)


def fix_order(update: List[int], rules: set[tuple[int, int]]) -> List[int]:
    return update.sort(
        key=cmp_to_key(lambda a, b: -1 if (a, b) in rules else int((b, a) in rules))
    )


def middle(update: List[int]) -> int:
    return update[len(update) // 2]


def part_one(data: ParsedData):
    rules, updates = data
    return updates.filter(lambda u: fix_order(u, rules) == u).map(middle).sum()


def part_two(data: ParsedData):
    rules, updates = data
    return (
        updates.map(lambda update: (update, fix_order(update, rules)))
        .star_filter(lambda update, fixed: update != fixed)
        .star_map(lambda _, fixed: middle(fixed))
        .sum()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
