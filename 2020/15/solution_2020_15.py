from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def nth_spoken(starting: ParsedData, turns: int) -> int:
    """The number spoken on turn `turns`.

    Only the last turn each number was spoken matters, so keep that in a flat
    list indexed by number (0 = never): no number can grow beyond `turns`.
    """
    last_seen = [0] * turns
    for turn, number in starting[:-1].enumerate():
        last_seen[number] = turn + 1

    number = starting.last()
    for turn in range(starting.length(), turns):
        previous, last_seen[number] = last_seen[number], turn
        number = turn - previous if previous else 0

    return number


def part_one(data: ParsedData):
    return nth_spoken(data, 2020)


def part_two(data: ParsedData):
    return nth_spoken(data, 30_000_000)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
