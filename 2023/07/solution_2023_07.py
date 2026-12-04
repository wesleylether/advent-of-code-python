from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(str.split).map(lambda hand: (hand[0], int(hand[1])))


def strength(hand: str, jokers: bool) -> tuple:
    order = "J23456789TQKA" if jokers else "23456789TJQKA"
    cards = hand.replace("J", "") if jokers else hand
    counts = sorted(List(cards).counts().values(), reverse=True) or [0]
    # Jokers join the largest group.
    counts[0] += len(hand) - len(cards)
    return counts, [order.index(card) for card in hand]


def winnings(hands: ParsedData, jokers: bool) -> int:
    ranked = hands.sort(key=lambda hand: strength(hand[0], jokers))
    return ranked.enumerate_map(lambda rank, hand: (rank + 1) * hand[1]).sum()


def part_one(data: ParsedData):
    return winnings(data, jokers=False)


def part_two(data: ParsedData):
    return winnings(data, jokers=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
