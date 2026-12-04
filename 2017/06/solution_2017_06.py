from modules import find_cycle, ints
from modules.advent_of_code import solve

ParsedData = tuple[int, ...]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(ints(data))


def redistribute(banks: ParsedData) -> ParsedData:
    banks, size = list(banks), len(banks)
    fullest = banks.index(max(banks))
    blocks, banks[fullest] = banks[fullest], 0
    for offset in range(1, blocks + 1):
        banks[(fullest + offset) % size] += 1

    return tuple(banks)


def part_one(data: ParsedData):
    offset, length, _ = find_cycle(data, redistribute)
    return offset + length


def part_two(data: ParsedData):
    _, length, _ = find_cycle(data, redistribute)
    return length


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
