import re
from itertools import count, cycle
from math import lcm

from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = tuple[str, dict[str, tuple[str, str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    instructions, network = blocks(data)
    nodes = lines(network).map(lambda line: re.findall(r"\w+", line))
    return instructions, {node: (left, right) for node, left, right in nodes}


def steps(data: ParsedData, node: str, is_end) -> int:
    instructions, network = data
    for step, turn in zip(count(1), cycle(instructions)):
        node = network[node][turn == "R"]
        if is_end(node):
            return step


def part_one(data: ParsedData):
    return steps(data, "AAA", lambda node: node == "ZZZ")


def part_two(data: ParsedData):
    # Every ghost loops back to its start in the same number of steps.
    starts = List(data[1]).filter(lambda node: node.endswith("A"))
    return lcm(*starts.map(lambda node: steps(data, node, lambda n: n.endswith("Z"))))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
