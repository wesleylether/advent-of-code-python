import operator

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: int(line[1:]) * (-1 if line[0] == "L" else 1))


def positions(rotations: ParsedData) -> List[int]:
    """Dial positions without wrapping around, starting at 50."""
    return rotations.accumulate(operator.add, 50)


def zero_passes(start: int, end: int) -> int:
    if end > start:
        return end // 100 - start // 100

    return (start - 1) // 100 - (end - 1) // 100


def part_one(data: ParsedData):
    return positions(data)[1:].count_if(lambda position: position % 100 == 0)


def part_two(data: ParsedData):
    return positions(data).pairs().star_map(zero_passes).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
