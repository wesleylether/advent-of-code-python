from collections import Counter
from itertools import count

from modules import Grid
from modules.advent_of_code import solve

Position = tuple[int, int]
ParsedData = frozenset[Position]

# Proposals: the three positions to check and the direction to move.
PROPOSALS = [
    ([(-1, -1), (0, -1), (1, -1)], (0, -1)),
    ([(-1, 1), (0, 1), (1, 1)], (0, 1)),
    ([(-1, -1), (-1, 0), (-1, 1)], (-1, 0)),
    ([(1, -1), (1, 0), (1, 1)], (1, 0)),
]
AROUND = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return frozenset(Grid.from_string(data).find_all("#"))


def move_round(elves: ParsedData, number: int) -> ParsedData:
    def proposal(elf: Position) -> Position:
        x, y = elf
        if all((x + dx, y + dy) not in elves for dx, dy in AROUND):
            return elf
        for i in range(4):
            checks, (dx, dy) = PROPOSALS[(number + i) % 4]
            if all((x + cx, y + cy) not in elves for cx, cy in checks):
                return x + dx, y + dy
        return elf

    proposed = {elf: proposal(elf) for elf in elves}
    crowded = Counter(proposed.values())
    return frozenset(
        target if crowded[target] == 1 else elf for elf, target in proposed.items()
    )


def part_one(data: ParsedData):
    elves = data
    for number in range(10):
        elves = move_round(elves, number)
    xs, ys = [x for x, _ in elves], [y for _, y in elves]
    return (max(xs) - min(xs) + 1) * (max(ys) - min(ys) + 1) - len(elves)


def part_two(data: ParsedData):
    elves = data
    for number in count():
        moved = move_round(elves, number)
        if moved == elves:
            return number + 1
        elves = moved


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
