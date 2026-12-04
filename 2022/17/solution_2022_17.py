from modules import List
from modules.advent_of_code import solve

# Rocks as cells (x, y) with y going up, at their spawn spot.
ROCKS = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
    [(0, 0), (0, 1), (0, 2), (0, 3)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
]
WIDTH = 7

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip()).map(lambda jet: 1 if jet == ">" else -1)


def fits(filled: set, shape, x: int, y: int) -> bool:
    return all(
        0 <= x + dx < WIDTH and y + dy >= 0 and (x + dx, y + dy) not in filled
        for dx, dy in shape
    )


def tower_height(jets: ParsedData, rocks: int) -> int:
    filled, tops, jet, rock = set(), [0] * WIDTH, 0, 0
    seen, skipped = {}, 0
    while rock < rocks:
        shape = ROCKS[rock % len(ROCKS)]
        x, y = 2, max(tops) + 3
        while True:
            if fits(filled, shape, x + jets[jet], y):
                x += jets[jet]
            jet = (jet + 1) % len(jets)
            if not fits(filled, shape, x, y - 1):
                break
            y -= 1

        for dx, dy in shape:
            filled.add((x + dx, y + dy))
            tops[x + dx] = max(tops[x + dx], y + dy + 1)
        rock += 1

        # Once the same rock, jet and tower top shape come back, the tower
        # repeats: skip as many whole cycles as fit.
        height = max(tops)
        key = (rock % len(ROCKS), jet, tuple(height - top for top in tops))
        if key in seen and not skipped:
            previous_rock, previous_height = seen[key]
            repeats = (rocks - rock) // (rock - previous_rock)
            rock += repeats * (rock - previous_rock)
            skipped = repeats * (height - previous_height)
        seen[key] = rock, height

    return max(tops) + skipped


def part_one(data: ParsedData):
    return tower_height(data, 2022)


def part_two(data: ParsedData):
    return tower_height(data, 1_000_000_000_000)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
