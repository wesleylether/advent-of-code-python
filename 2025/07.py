from collections import Counter

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = tuple[int, List[set[int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rows = lines(data)
    return rows[0].index("S"), rows[1:].map(
        lambda row: {x for x, cell in enumerate(row) if cell == "^"}
    )


def fire(data: ParsedData) -> tuple[int, int]:
    """Number of splits, and number of timelines at the bottom of the manifold."""
    start, rows = data
    beams, splits = Counter({start: 1}), 0
    for splitters in rows:
        hits = beams.keys() & splitters
        splits += len(hits)
        next_beams = Counter({x: n for x, n in beams.items() if x not in hits})
        for x in hits:
            next_beams[x - 1] += beams[x]
            next_beams[x + 1] += beams[x]
        beams = next_beams

    return splits, beams.total()


def part_one(data: ParsedData):
    splits, _ = fire(data)
    return splits


def part_two(data: ParsedData):
    _, timelines = fire(data)
    return timelines


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
