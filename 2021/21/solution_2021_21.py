from functools import cache
from itertools import count, cycle

from modules import List, ints, lines
from modules.advent_of_code import solve

# How often each total comes up when rolling the Dirac die three times.
DIRAC = List([1, 2, 3]).cartesian(repeat=3).map(sum).counts()

ParsedData = tuple[int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(lines(data).map(lambda line: ints(line).last()))


def move(position: int, steps: int) -> int:
    return (position + steps - 1) % 10 + 1


@cache
def wins(position: int, other: int, score: int, other_score: int) -> tuple[int, int]:
    """Universes in which the player to move, and the other player, win."""
    if other_score >= 21:
        return 0, 1
    mine, theirs = 0, 0
    for roll, times in DIRAC.items():
        landed = move(position, roll)
        their_wins, my_wins = wins(other, landed, other_score, score + landed)
        mine, theirs = mine + times * my_wins, theirs + times * their_wins
    return mine, theirs


def part_one(data: ParsedData):
    die = cycle(range(1, 101))
    positions, scores = list(data), [0, 0]
    for turn in count():
        player = turn % 2
        positions[player] = move(positions[player], next(die) + next(die) + next(die))
        scores[player] += positions[player]
        if scores[player] >= 1000:
            return scores[1 - player] * (turn + 1) * 3


def part_two(data: ParsedData):
    return max(wins(data[0], data[1], 0, 0))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
