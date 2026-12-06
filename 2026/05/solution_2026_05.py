import re
from collections import deque
from typing import Callable

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[Callable[[int], int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def make_op(token: str) -> Callable[[int], int]:
        if token == "oct":
            return lambda n: int(f"{n:o}")
        if token == "bksp":
            return lambda n: n // 10
        if "->" in token:
            a, b = token.split("->")
            return lambda n: int(str(n).replace(a, b))
        if token[0] == "*":
            x = int(token[1:])
            return lambda n: n * x
        if token[0] == "/":
            x = int(token[1:])
            return lambda n: n // x
        return lambda n: int(str(n) + token)

    return List(re.findall(r"\[([^]]+)]", data)).map(make_op)


def part_one(data: ParsedData):
    return (
        List(range(1, 4))
        .map(lambda r: data.cartesian(repeat=r))
        .chain()
        .map(lambda combo: List(combo).reduce(lambda n, op: op(n), 0))
        .unique()
        .sum()
    )


def part_two(data: ParsedData):
    seen = {0}
    queue = deque([0])
    while queue:
        n = queue.popleft()
        for op in data:
            m = op(n)
            if m < 10_000 and m not in seen:
                seen.add(m)
                queue.append(m)

    return List(seen).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
