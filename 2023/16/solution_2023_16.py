from modules import Direction, Grid, List, bfs
from modules.advent_of_code import solve

ParsedData = Grid

# How a beam continues on every tile, per direction it moves in.
# A mirror swaps dx and dy ("/" also flips their sign).
SPLIT = {
    "/": lambda d: [Direction((-d.dy, -d.dx))],
    "\\": lambda d: [Direction((d.dy, d.dx))],
    "|": lambda d: [Direction.Up, Direction.Down] if d.dx else [d],
    "-": lambda d: [Direction.Left, Direction.Right] if d.dy else [d],
    ".": lambda d: [d],
}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def energized(contraption: Grid, start: tuple[tuple[int, int], Direction]) -> int:
    def beams(state):
        position, direction = state
        for turned in SPLIT[contraption[position]](direction):
            target = turned.move(position)
            if target in contraption:
                yield target, turned

    return len({position for (position, _), _ in bfs(start, beams)})


def part_one(data: ParsedData):
    return energized(data, ((0, 0), Direction.Right))


def part_two(data: ParsedData):
    w, h = data.width, data.height
    starts = (
        List(range(h)).map(
            lambda y: [((0, y), Direction.Right), ((w - 1, y), Direction.Left)]
        )
        + List(range(w)).map(
            lambda x: [((x, 0), Direction.Down), ((x, h - 1), Direction.Up)]
        )
    ).chain()
    return starts.map(lambda start: energized(data, start)).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
