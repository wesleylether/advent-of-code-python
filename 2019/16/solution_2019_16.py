from itertools import accumulate

from modules import List, digits
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return digits(data)


def phase(signal: list[int]) -> list[int]:
    # Output digit i sums blocks of i + 1 digits with the pattern 0, 1, 0, -1;
    # prefix sums give every block sum at once.
    prefix = [0, *accumulate(signal)]
    size = len(signal)
    result = []
    for i in range(1, size + 1):
        total, sign = 0, 1
        for start in range(i - 1, size, 2 * i):
            total += sign * (prefix[min(start + i, size)] - prefix[start])
            sign = -sign
        result.append(abs(total) % 10)

    return result


def part_one(data: ParsedData):
    signal = List(range(100)).reduce(lambda s, _: phase(s), list(data))
    return List(signal[:8]).join()


def part_two(data: ParsedData):
    # The offset lies in the second half, where every digit is just the sum of
    # all digits after it: one suffix sum per phase.
    offset = int(List(data[:7]).join())
    signal = (list(data) * 10_000)[offset:][::-1]
    for _ in range(100):
        signal = [total % 10 for total in accumulate(signal)]
    return List(signal[::-1][:8]).join()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
