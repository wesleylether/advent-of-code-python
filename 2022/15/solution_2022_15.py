from modules import List, ints, lines, manhattan, merge_ranges
from modules.advent_of_code import solve

# Every sensor with its closest beacon: (sx, sy, bx, by).
ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def covered(sensors: ParsedData, row: int) -> List[tuple[int, int]]:
    """The ranges of x on `row` that some sensor covers."""

    def reach(sx, sy, bx, by):
        width = manhattan((sx, sy), (bx, by)) - abs(sy - row)
        return (sx - width, sx + width) if width >= 0 else None

    return merge_ranges(sensors.star_map(reach).filter(None))


def part_one(data: ParsedData, row=2_000_000):
    beacons = data.filter(lambda s: s[3] == row).map(lambda s: s[2]).unique()
    return covered(data, row).star_map(lambda low, high: high - low + 1).sum() - len(
        beacons
    )


def part_two(data: ParsedData, size=4_000_000):
    # The distress beacon lies just outside the reach of several sensors: on
    # the crossing of two of those diagonal edges, y = x + a and y = -x + b.
    sensors = data.map(lambda s: (s[0], s[1], manhattan(s[:2], s[2:])))
    rising = sensors.map(
        lambda s: [s[1] - s[0] + s[2] + 1, s[1] - s[0] - s[2] - 1]
    ).chain()
    falling = sensors.map(
        lambda s: [s[1] + s[0] + s[2] + 1, s[1] + s[0] - s[2] - 1]
    ).chain()
    return (
        rising.unique()
        .cartesian(falling.unique())
        .star_map(lambda a, b: ((b - a) // 2, (a + b) // 2))
        .filter(lambda p: 0 <= p[0] <= size and 0 <= p[1] <= size)
        .filter(lambda p: sensors.all(lambda s: manhattan(p, s[:2]) > s[2]))
        .map(lambda p: p[0] * 4_000_000 + p[1])
        .first()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
