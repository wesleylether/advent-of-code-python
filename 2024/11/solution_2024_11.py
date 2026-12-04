from collections import Counter

from modules import List, ints
from modules.advent_of_code import solve

ParsedData = Counter


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data).counts()


def change(stone: int) -> tuple[int, ...]:
    digits = str(stone)
    if stone == 0:
        return (1,)
    if len(digits) % 2 == 0:
        middle = len(digits) // 2
        return int(digits[:middle]), int(digits[middle:])

    return (stone * 2024,)


def blink(stones: Counter) -> Counter:
    new_stones = Counter()
    for stone, amount in stones.items():
        for new_stone in change(stone):
            new_stones[new_stone] += amount

    return new_stones


def count_stones(stones: Counter, blinks: int) -> int:
    return List(range(blinks)).reduce(lambda s, _: blink(s), stones).total()


def part_one(data: ParsedData):
    return count_stones(data, 25)


def part_two(data: ParsedData):
    return count_stones(data, 75)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
