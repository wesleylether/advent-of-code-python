from collections import deque

from modules import ints
from modules.advent_of_code import solve

ParsedData = tuple[int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(ints(data))


def high_score(players: int, last_marble: int) -> int:
    circle, scores = deque([0]), [0] * players
    for marble in range(1, last_marble + 1):
        if marble % 23 == 0:
            circle.rotate(7)
            scores[marble % players] += marble + circle.pop()
            circle.rotate(-1)
        else:
            circle.rotate(-1)
            circle.append(marble)

    return max(scores)


def part_one(data: ParsedData):
    players, last_marble = data
    return high_score(players, last_marble)


def part_two(data: ParsedData):
    players, last_marble = data
    return high_score(players, last_marble * 100)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
