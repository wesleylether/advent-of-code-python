import re
from dataclasses import dataclass
from math import isqrt

from modules import List, ints
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Parameters:
    seed: str
    start: int
    length: int


ParsedData = Parameters


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    start, length = ints(data)
    return Parameters(re.search(r"Seed: (\w+)", data)[1], start, length)


def step_of(seed: int, index: int) -> int:
    """The step that appended `index`: after step N the string is seed + N(N+1)/2 long."""
    step = (isqrt(8 * (index - seed) + 1) - 1) // 2
    return step + 1 if seed + step * (step + 1) // 2 <= index else step


def letter(seed: str, index: int) -> str:
    """The letter at `index` (0-based) without building the string.

    Step N appends the N letters from index N - 1 reversed, so its k-th letter is the
    letter at 2N - 2 - k. That index is far smaller, so follow it back into the seed.
    """
    while index >= len(seed):
        step = step_of(len(seed), index)
        index = 2 * step - 2 - (index - len(seed) - (step - 1) * step // 2)
    return seed[index]


def part_one(data: ParsedData):
    return (
        List(range(data.start - 1, data.start - 1 + data.length))
        .map(lambda index: letter(data.seed, index))
        .join("")
    )


# Answers
# ==========================================================================
solve(part_one, parse)
