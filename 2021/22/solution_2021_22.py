from collections import Counter
from dataclasses import dataclass

from modules import List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Cuboid:
    on: bool
    bounds: tuple[int, int, int, int, int, int]

    def volume(self) -> int:
        x1, x2, y1, y2, z1, z2 = self.bounds
        return (x2 - x1 + 1) * (y2 - y1 + 1) * (z2 - z1 + 1)

    def overlap(self, other: tuple) -> tuple | None:
        lows = [max(a, b) for a, b in zip(self.bounds[::2], other[::2])]
        highs = [min(a, b) for a, b in zip(self.bounds[1::2], other[1::2])]
        if any(low > high for low, high in zip(lows, highs)):
            return None
        return lows[0], highs[0], lows[1], highs[1], lows[2], highs[2]


ParsedData = List[Cuboid]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: Cuboid(line.startswith("on"), tuple(ints(line)))
    )


def cubes_on(steps: ParsedData) -> int:
    # Keep signed cuboids: every overlap with an earlier cuboid is subtracted
    # once (or added back when it was itself a subtraction).
    signs = Counter()
    for step in steps:
        update = Counter()
        for bounds, sign in signs.items():
            if overlap := step.overlap(bounds):
                update[overlap] -= sign
        if step.on:
            update[step.bounds] += 1
        signs.update(update)
    return sum(Cuboid(True, bounds).volume() * sign for bounds, sign in signs.items())


def part_one(data: ParsedData):
    return cubes_on(data.filter(lambda c: all(-50 <= v <= 50 for v in c.bounds)))


def part_two(data: ParsedData):
    return cubes_on(data)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
