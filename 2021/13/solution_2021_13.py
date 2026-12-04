from modules import Grid, List, blocks, ints, lines
from modules.advent_of_code import solve

Dot = tuple[int, int]
ParsedData = tuple[frozenset[Dot], List[tuple[str, int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    dots, folds = blocks(data)
    return (
        frozenset(lines(dots).map(ints).map(tuple)),
        lines(folds).map(lambda line: (line[11], int(line[13:]))),
    )


def fold(dots: frozenset[Dot], instruction: tuple[str, int]) -> frozenset[Dot]:
    axis, line = instruction

    def mirror(value: int) -> int:
        return 2 * line - value if value > line else value

    return frozenset((mirror(x), y) if axis == "x" else (x, mirror(y)) for x, y in dots)


def part_one(data: ParsedData):
    dots, folds = data
    return len(fold(dots, folds[0]))


def part_two(data: ParsedData):
    dots, folds = data
    return f"\n{Grid.from_points(folds.reduce(fold, dots))}"


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
