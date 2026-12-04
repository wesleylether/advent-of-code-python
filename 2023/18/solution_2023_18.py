from modules import Direction, List, lines
from modules.advent_of_code import solve

STEPS = {
    "U": Direction.Up,
    "R": Direction.Right,
    "D": Direction.Down,
    "L": Direction.Left,
}

# Per instruction (direction, meters, color).
ParsedData = List[tuple[str, int, str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(str.split).map(lambda p: (p[0], int(p[1]), p[2][2:-1]))


def lagoon(plan: List[tuple[Direction, int]]) -> int:
    # Shoelace for the area within the trench, Pick's theorem adds the trench itself.
    corners = plan.accumulate(
        lambda position, step: step[0].move(position, step[1]), (0, 0)
    )
    area = (
        abs(corners.pairs().star_map(lambda a, b: a[0] * b[1] - a[1] * b[0]).sum()) // 2
    )
    boundary = plan.map(lambda step: step[1]).sum()
    return area + boundary // 2 + 1


def part_one(data: ParsedData):
    return lagoon(data.star_map(lambda d, meters, _: (STEPS[d], meters)))


def part_two(data: ParsedData):
    # The color holds the real instruction: five hex digits and a direction.
    return lagoon(
        data.star_map(
            lambda _, __, color: (STEPS["RDLU"[int(color[5])]], int(color[:5], 16))
        )
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
