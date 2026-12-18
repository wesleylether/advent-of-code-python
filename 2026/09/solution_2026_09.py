from modules import Direction, Grid, List
from modules.advent_of_code import solve

ParsedData = Grid

SHAPES = {
    "|": {Direction.Up, Direction.Down},
    "-": {Direction.Left, Direction.Right},
    "F": {Direction.Down, Direction.Right},
    "7": {Direction.Down, Direction.Left},
    "L": {Direction.Up, Direction.Right},
    "J": {Direction.Up, Direction.Left},
    "#": set(),
}
PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def fits(options: dict, pos, shape: str) -> bool:
    """Whether every side of `shape` at `pos` agrees with some option of that neighbor.

    The outside of the board behaves like an obstruction.
    """
    return all(
        any(
            (direction in SHAPES[shape]) == (direction.opposite() in SHAPES[other])
            for other in options.get(direction.move(pos), "#")
        )
        for direction in Direction.orthogonal()
    )


def deduce(data: ParsedData) -> dict:
    """The shapes each tile can still have, narrowed down until nothing changes."""
    options = {
        pos: set(SHAPES) - {"#"} if value == "." else {value} for value, pos in data
    }
    changed = True
    while changed:
        changed = False
        for pos, shapes in options.items():
            possible = {shape for shape in shapes if fits(options, pos, shape)}
            if possible != shapes:
                options[pos], changed = possible, True
    return options


def print_time(pos, shape: str) -> int:
    x, y = pos
    return PRINT_TIMES[shape] * (1 + y + 1000 * x)


def part_one(data: ParsedData):
    return (
        List(deduce(data).items())
        .star_filter(lambda pos, shapes: len(shapes) == 1 and shapes != {"#"})
        .star_map(lambda pos, shapes: print_time(pos, *shapes))
        .sum()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
