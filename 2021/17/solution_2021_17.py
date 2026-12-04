from modules import List, ints
from modules.advent_of_code import solve

ParsedData = tuple[int, int, int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(ints(data))


def hits(target: ParsedData, dx: int, dy: int) -> bool:
    x_min, x_max, y_min, y_max = target
    x, y = 0, 0
    while x <= x_max and y >= y_min:
        if x >= x_min and y <= y_max:
            return True
        x, y, dx, dy = x + dx, y + dy, max(dx - 1, 0), dy - 1
    return False


def part_one(data: ParsedData):
    # Going up with speed v, the probe comes down at y = 0 with speed -(v + 1):
    # the fastest that still hits the bottom of the target is v = -y_min - 1.
    speed = -data[2] - 1
    return speed * (speed + 1) // 2


def part_two(data: ParsedData):
    x_min, x_max, y_min, _ = data
    return (
        List(range(1, x_max + 1))
        .cartesian(range(y_min, -y_min))
        .star_count_if(lambda dx, dy: hits(data, dx, dy))
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
