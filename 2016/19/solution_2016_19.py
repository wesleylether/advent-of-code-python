from modules import List
from modules.advent_of_code import solve

ParsedData = int


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return int(data)


def part_one(data: ParsedData):
    # Josephus with k = 2: 2 * (n - largest power of two <= n) + 1
    return 2 * (data - (1 << (data.bit_length() - 1))) + 1


def part_two(data: ParsedData):
    # Stealing from across the circle follows the powers of three.
    power = (
        List(range(data.bit_length()))
        .map(lambda k: 3**k)
        .filter(lambda p: p < data)
        .max()
    )
    return data - power if data <= 2 * power else 2 * data - 3 * power


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
