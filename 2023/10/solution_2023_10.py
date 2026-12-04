from modules import Direction, Grid, List
from modules.advent_of_code import solve

# The directions every pipe connects.
PIPES = {
    "|": (Direction.Up, Direction.Down),
    "-": (Direction.Left, Direction.Right),
    "L": (Direction.Up, Direction.Right),
    "J": (Direction.Up, Direction.Left),
    "7": (Direction.Down, Direction.Left),
    "F": (Direction.Down, Direction.Right),
}

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def loop(field: Grid) -> List[tuple[int, int]]:
    """The positions of the main loop in order, starting at S."""
    start = field.find("S")
    direction = next(
        d
        for d in Direction.orthogonal()
        if d.opposite() in PIPES.get(field.get(d.move(start)), ())
    )
    path, position = List([start]), direction.move(start)
    while position != start:
        path.append(position)
        a, b = PIPES[field[position]]
        direction = b if a == direction.opposite() else a
        position = direction.move(position)
    return path


def part_one(data: ParsedData):
    return len(loop(data)) // 2


def part_two(data: ParsedData):
    # Shoelace gives the area inside the loop, Pick's theorem the tiles in it.
    path = loop(data)
    corners = List([*path, path[0]]).pairs()
    area = abs(corners.star_map(lambda a, b: a[0] * b[1] - a[1] * b[0]).sum()) // 2
    return area - len(path) // 2 + 1


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
