from dataclasses import dataclass

from modules import List, ints
from modules.advent_of_code import solve

FIRST_CODE = 20151125
MULTIPLIER = 252533
MODULUS = 33554393


@dataclass
class Coordinate:
    row: int
    column: int

    @property
    def index(self) -> int:
        diagonal = self.row + self.column - 1
        return List(range(diagonal)).sum() + self.column - 1

    @property
    def code(self) -> int:
        return FIRST_CODE * pow(MULTIPLIER, self.index, MODULUS) % MODULUS


ParsedData = Coordinate


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Coordinate(*ints(data))


def part_one(data: ParsedData):
    return data.code


# Answers
# ==========================================================================
solve(part_one, parse)
