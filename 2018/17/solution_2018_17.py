from dataclasses import dataclass, field

from modules import ints, lines
from modules.advent_of_code import solve

Position = tuple[int, int]
ParsedData = set[Position]


@dataclass
class Reservoir:
    clay: set[Position]
    flowing: set[Position] = field(default_factory=set)
    still: set[Position] = field(default_factory=set)

    def solid(self, position: Position) -> bool:
        return position in self.clay or position in self.still

    def fall(self, x: int, y: int):
        """Water falls down from (x, y) and fills whatever it lands in."""
        bottom = max(y for _, y in self.clay)
        while not self.solid((x, y + 1)):
            self.flowing.add((x, y))
            if y >= bottom or (x, y + 1) in self.flowing:
                return
            y += 1

        while True:
            left, left_wall = self.spread(x, y, -1)
            right, right_wall = self.spread(x, y, 1)
            level = {(i, y) for i in range(left, right + 1)}
            if not (left_wall and right_wall):
                self.flowing |= level
                for edge, wall in ((left, left_wall), (right, right_wall)):
                    if not wall:
                        self.fall(edge, y)
                return

            self.still |= level
            self.flowing -= level
            y -= 1

    def spread(self, x: int, y: int, dx: int) -> tuple[int, bool]:
        """How far water spreads sideways and whether a wall stops it."""
        while self.solid((x, y + 1)):
            if (x + dx, y) in self.clay:
                return x, True
            x += dx
        return x, False


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    clay = set()
    for line in lines(data):
        fixed, start, end = ints(line)
        for value in range(start, end + 1):
            clay.add((fixed, value) if line[0] == "x" else (value, fixed))

    return clay


def fill(clay: ParsedData) -> Reservoir:
    reservoir = Reservoir(clay)
    reservoir.fall(500, 0)
    return reservoir


def in_scan(clay: ParsedData, water: set[Position]) -> int:
    top, bottom = min(y for _, y in clay), max(y for _, y in clay)
    return sum(top <= y <= bottom for _, y in water)


def part_one(data: ParsedData):
    reservoir = fill(data)
    return in_scan(data, reservoir.flowing | reservoir.still)


def part_two(data: ParsedData):
    return in_scan(data, fill(data).still)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
