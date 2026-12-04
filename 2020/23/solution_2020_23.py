from modules import List, digits
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return digits(data)


def play(cups: list[int], moves: int) -> list[int]:
    """`following[cup]` is the cup clockwise next to it after all the moves."""
    following = [0] * (len(cups) + 1)
    for cup, after in zip(cups, cups[1:] + cups[:1]):
        following[cup] = after

    current, highest = cups[0], len(cups)
    for _ in range(moves):
        first = following[current]
        second = following[first]
        third = following[second]
        destination = current - 1 or highest
        while destination in (first, second, third):
            destination = destination - 1 or highest
        following[current] = following[third]
        following[third] = following[destination]
        following[destination] = first
        current = following[current]

    return following


def part_one(data: ParsedData, moves=100):
    following, cup, labels = play(list(data), moves), 1, ""
    while (cup := following[cup]) != 1:
        labels += str(cup)
    return labels


def part_two(data: ParsedData):
    following = play([*data, *range(len(data) + 1, 1_000_001)], 10_000_000)
    return following[1] * following[following[1]]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
