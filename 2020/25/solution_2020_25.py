from modules import ints
from modules.advent_of_code import solve

MODULUS = 20201227

ParsedData = tuple[int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(ints(data))


def loop_size(public_key: int) -> int:
    value, loops = 1, 0
    while value != public_key:
        value, loops = value * 7 % MODULUS, loops + 1
    return loops


def part_one(data: ParsedData):
    card, door = data
    return pow(door, loop_size(card), MODULUS)


# Answers
# ==========================================================================
solve(part_one, parse)
