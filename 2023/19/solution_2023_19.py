import re
from math import prod

from modules import List, blocks, ints, lines
from modules.advent_of_code import solve

# Every workflow as rules (category, comparison, value, target); the last
# rule has no condition.
Workflows = dict[str, list[tuple[str, str, int, str]]]
ParsedData = tuple[Workflows, List[dict[str, int]]]


# Start coding here
# ==========================================================================
def rule_parts(rule: str) -> tuple[str, str, int, str]:
    if match := re.match(r"(\w)([<>])(\d+):(\w+)", rule):
        category, comparison, value, target = match.groups()
        return category, comparison, int(value), target
    return "", "", 0, rule


def split(values: range, comparison: str, value: int) -> tuple[range, range]:
    """The values that pass the comparison and the ones that fail it."""
    edge = value if comparison == "<" else value + 1
    low, high = range(values.start, min(values.stop, edge)), range(
        max(values.start, edge), values.stop
    )
    return (low, high) if comparison == "<" else (high, low)


def parse(data) -> ParsedData:
    workflow_block, part_block = blocks(data)
    workflows = {}
    for line in lines(workflow_block):
        name, rules = re.match(r"(\w+)\{(.*)\}", line).groups()
        workflows[name] = [rule_parts(rule) for rule in rules.split(",")]
    parts = lines(part_block).map(lambda line: dict(zip("xmas", ints(line))))
    return workflows, parts


def accepted(workflows: Workflows, ranges: dict[str, range], name: str = "in") -> int:
    """How many combinations within `ranges` end up accepted."""
    if name == "R":
        return 0
    if name == "A":
        return prod(len(r) for r in ranges.values())

    total = 0
    for category, comparison, value, target in workflows[name]:
        if not category:
            return total + accepted(workflows, ranges, target)
        passing, failing = split(ranges[category], comparison, value)
        if passing:
            total += accepted(workflows, {**ranges, category: passing}, target)
        if not failing:
            return total
        ranges = {**ranges, category: failing}
    return total


def part_one(data: ParsedData):
    workflows, parts = data
    return (
        parts.filter(
            lambda part: accepted(
                workflows, {c: range(v, v + 1) for c, v in part.items()}
            )
        )
        .map(lambda part: sum(part.values()))
        .sum()
    )


def part_two(data: ParsedData):
    return accepted(data[0], {category: range(1, 4001) for category in "xmas"})


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
