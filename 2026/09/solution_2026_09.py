from dataclasses import dataclass, field

from modules import Direction, Grid, List
from modules.advent_of_code import solve

ParsedData = Grid
Edge = frozenset  # two neighboring tiles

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


@dataclass
class Loop:
    """The edges between traces while closing them into one loop: on, off or unknown (None).

    `ends` maps each end of a finished stretch of trace to its other end, so a closing
    edge can be refused until it would close the very last gap.
    """

    tiles: set
    edges: dict = field(default_factory=dict)
    ends: dict = field(default_factory=dict)
    on: int = 0

    def edges_of(self, pos) -> List[Edge]:
        return (
            List(Direction.orthogonal())
            .map(lambda direction: Edge({pos, direction.move(pos)}))
            .filter(lambda edge: edge in self.edges)
        )

    def set(self, edge: Edge, value: bool, todo: list):
        if self.edges[edge] is not None:
            if self.edges[edge] != value:
                raise ValueError("The traces cannot form one loop")
            return
        self.edges[edge] = value
        todo.extend(edge)
        if value:
            self.join(*edge, todo)

    def join(self, a, b, todo: list):
        self.on += 1
        end_a, end_b = self.ends.pop(a, a), self.ends.pop(b, b)
        if end_a == b:
            if self.on != len(self.tiles):
                raise ValueError("A loop closed before reaching every trace")
            return
        self.ends[end_a], self.ends[end_b] = end_b, end_a
        if self.edges.get(Edge({end_a, end_b}), False) is None:
            if self.on + 1 != len(self.tiles):
                self.set(Edge({end_a, end_b}), False, todo)

    def propagate(self, todo: list):
        """Every trace has exactly two edges: fill in what that forces."""
        while todo:
            edges = self.edges_of(todo.pop())
            on = edges.filter(lambda edge: self.edges[edge])
            unknown = edges.filter(lambda edge: self.edges[edge] is None)
            if on.length() > 2 or on.length() + unknown.length() < 2:
                raise ValueError("The traces cannot form one loop")
            if on.length() == 2 or on.length() + unknown.length() == 2:
                unknown.map(lambda edge: self.set(edge, on.length() < 2, todo))

    def shape(self, pos) -> str:
        directions = {
            direction
            for direction in Direction.orthogonal()
            if self.edges.get(Edge({pos, direction.move(pos)}))
        }
        return next(shape for shape, sides in SHAPES.items() if sides == directions)


def close_loop(data: ParsedData) -> dict:
    """The shape of every trace once all of them form a single closed loop."""
    tiles = {pos for value, pos in data if value != "#"}
    loop = Loop(tiles)
    loop.edges = {
        Edge({pos, direction.move(pos)}): None
        for pos in tiles
        for direction in Direction.orthogonal()
        if direction.move(pos) in tiles
    }
    todo = list(tiles)
    for value, pos in data:
        if value in PRINT_TIMES:
            for direction in Direction.orthogonal():
                if Edge({pos, direction.move(pos)}) in loop.edges:
                    loop.set(
                        Edge({pos, direction.move(pos)}),
                        direction in SHAPES[value],
                        todo,
                    )
    loop.propagate(todo)
    if None in loop.edges.values():
        raise ValueError("The loop is not fully determined")
    return {pos: loop.shape(pos) for pos in tiles}


def part_one(data: ParsedData):
    return (
        List(deduce(data).items())
        .star_filter(lambda pos, shapes: len(shapes) == 1 and shapes != {"#"})
        .star_map(lambda pos, shapes: print_time(pos, *shapes))
        .sum()
    )


def part_two(data: ParsedData):
    return List(close_loop(data).items()).star_map(print_time).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
