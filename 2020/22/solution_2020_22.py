from collections import deque

from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = tuple[tuple[int, ...], tuple[int, ...]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    first, second = blocks(data).map(lambda deck: tuple(lines(deck)[1:].map(int)))
    return first, second


def combat(first: tuple, second: tuple, recursive: bool) -> tuple[int, deque]:
    """The winner (0 or 1) and the winning deck."""
    decks, seen = (deque(first), deque(second)), set()
    while all(decks):
        if recursive:
            state = (tuple(decks[0]), tuple(decks[1]))
            if state in seen:
                return 0, decks[0]
            seen.add(state)

        cards = decks[0].popleft(), decks[1].popleft()
        if recursive and all(len(deck) >= card for deck, card in zip(decks, cards)):
            winner, _ = combat(
                tuple(decks[0])[: cards[0]], tuple(decks[1])[: cards[1]], True
            )
        else:
            winner = 0 if cards[0] > cards[1] else 1
        decks[winner].extend((cards[winner], cards[1 - winner]))

    winner = 0 if decks[0] else 1
    return winner, decks[winner]


def score(deck: deque) -> int:
    return List(reversed(deck)).enumerate_map(lambda i, card: (i + 1) * card).sum()


def part_one(data: ParsedData):
    return score(combat(*data, recursive=False)[1])


def part_two(data: ParsedData):
    return score(combat(*data, recursive=True)[1])


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
