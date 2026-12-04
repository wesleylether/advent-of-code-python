from modules import List, ints
from modules.advent_of_code import solve

KEY = 811589153

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def grove_coordinates(numbers: ParsedData, key: int = 1, rounds: int = 1) -> int:
    values = numbers.map(lambda n: n * key)
    # Mix the original indexes, so equal numbers stay apart.
    order = list(range(len(values)))
    for _ in range(rounds):
        for index, value in values.enumerate():
            position = order.index(index)
            order.pop(position)
            order.insert((position + value) % len(order), index)

    mixed = List(order).map(values.__getitem__)
    zero = mixed.index(0)
    return List([1000, 2000, 3000]).map(lambda n: mixed[(zero + n) % len(mixed)]).sum()


def part_one(data: ParsedData):
    return grove_coordinates(data)


def part_two(data: ParsedData):
    return grove_coordinates(data, KEY, 10)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
