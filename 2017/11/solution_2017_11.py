from modules import List
from modules.advent_of_code import solve

# Axial coordinates (q, r) for a hex grid with flat tops.
STEPS = {
    "n": (0, -1),
    "ne": (1, -1),
    "se": (1, 0),
    "s": (0, 1),
    "sw": (-1, 1),
    "nw": (-1, 0),
}

ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip().split(",")).map(STEPS.get)


def hex_distance(position: tuple[int, int]) -> int:
    q, r = position
    return max(abs(q), abs(r), abs(q + r))


def path(steps: ParsedData) -> List[tuple[int, int]]:
    return steps.accumulate(lambda a, b: (a[0] + b[0], a[1] + b[1]))


def part_one(data: ParsedData):
    return hex_distance(path(data).last())


def part_two(data: ParsedData):
    return path(data).map(hex_distance).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
