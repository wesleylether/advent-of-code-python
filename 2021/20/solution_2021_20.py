from modules import Grid, List, blocks
from modules.advent_of_code import solve

ParsedData = tuple[str, frozenset[tuple[int, int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    algorithm, image = blocks(data)
    return algorithm.replace("\n", ""), frozenset(Grid.from_string(image).find_all("#"))


def enhance(algorithm: str, state: tuple[frozenset, bool]) -> tuple[frozenset, bool]:
    """One enhancement; `background` is whether all the pixels far away are lit."""
    lit, background = state
    xs, ys = [x for x, _ in lit], [y for _, y in lit]
    x_range, y_range = range(min(xs) - 1, max(xs) + 2), range(min(ys) - 1, max(ys) + 2)

    def is_lit(x: int, y: int) -> bool:
        if x in x_range[1:-1] and y in y_range[1:-1]:
            return (x, y) in lit
        return background

    def index(x: int, y: int) -> int:
        bits = (is_lit(x + dx, y + dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        return int("".join("1" if bit else "0" for bit in bits), 2)

    enhanced = frozenset(
        (x, y) for x in x_range for y in y_range if algorithm[index(x, y)] == "#"
    )
    return enhanced, algorithm[511 if background else 0] == "#"


def lit_after(data: ParsedData, times: int) -> int:
    algorithm, image = data
    lit, _ = List(range(times)).reduce(
        lambda s, _: enhance(algorithm, s), (image, False)
    )
    return len(lit)


def part_one(data: ParsedData):
    return lit_after(data, 2)


def part_two(data: ParsedData):
    return lit_after(data, 50)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
