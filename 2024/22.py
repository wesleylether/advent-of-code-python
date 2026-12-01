from collections import Counter

from modules import List, ints
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def evolve(secret: int) -> int:
    secret = (secret ^ (secret * 64)) % 16777216
    secret = (secret ^ (secret // 32)) % 16777216
    return (secret ^ (secret * 2048)) % 16777216


def secrets(secret: int) -> List[int]:
    """The initial secret followed by the next 2000 secrets."""
    return List(range(2000)).accumulate(lambda current, _: evolve(current), secret)


def first_offers(secret: int) -> dict[tuple[int, ...], int]:
    """Price for each sequence of four price changes, at its first occurrence."""
    prices = secrets(secret).map(lambda s: s % 10)
    changes = prices.diffs()
    offers = {}
    for i in range(len(changes) - 3):
        offers.setdefault(tuple(changes[i : i + 4]), prices[i + 4])

    return offers


def part_one(data: ParsedData):
    return data.map(lambda secret: secrets(secret).last()).sum()


def part_two(data: ParsedData):
    bananas = Counter()
    for offers in data.map(first_offers):
        bananas.update(offers)

    return max(bananas.values())


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
