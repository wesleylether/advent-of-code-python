from modules import List, blocks, ints
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return blocks(data).map(ints)


def tokens(machine: List[int], offset: int = 0, max_presses: int | None = None) -> int:
    """Solve both button equations with Cramer's rule; 0 tokens when impossible."""
    ax, ay, bx, by, px, py = machine
    px, py = px + offset, py + offset
    determinant = ax * by - ay * bx
    a, a_rest = divmod(px * by - py * bx, determinant)
    b, b_rest = divmod(ax * py - ay * px, determinant)

    if a_rest or b_rest or a < 0 or b < 0:
        return 0
    if max_presses is not None and (a > max_presses or b > max_presses):
        return 0

    return 3 * a + b


def part_one(data: ParsedData):
    return data.map(lambda machine: tokens(machine, max_presses=100)).sum()


def part_two(data: ParsedData):
    return data.map(lambda machine: tokens(machine, offset=10_000_000_000_000)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
