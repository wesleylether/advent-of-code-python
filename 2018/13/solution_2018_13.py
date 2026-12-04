from dataclasses import dataclass

from modules import Direction, Grid, restore_first_line
from modules.advent_of_code import solve

CARTS = {
    "^": Direction.Up,
    ">": Direction.Right,
    "v": Direction.Down,
    "<": Direction.Left,
}
# A cart on a curve: "/" turns right when moving up or down, "\" turns left.
CURVES = {
    "/": lambda d: (
        d.turn_right() if d in (Direction.Up, Direction.Down) else d.turn_left()
    ),
    "\\": lambda d: (
        d.turn_left() if d in (Direction.Up, Direction.Down) else d.turn_right()
    ),
}
INTERSECTION = (Direction.turn_left, lambda d: d, Direction.turn_right)


@dataclass
class Cart:
    position: tuple[int, int]
    direction: Direction
    turns: int = 0
    crashed: bool = False

    def move(self, tracks: Grid):
        self.position = self.direction.move(self.position)
        track = tracks[self.position]
        if track in CURVES:
            self.direction = CURVES[track](self.direction)
        elif track == "+":
            self.direction = INTERSECTION[self.turns % 3](self.direction)
            self.turns += 1


ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(restore_first_line(data))


def crashes(tracks: Grid):
    """Yields the position of every crash and finally the position of the last cart."""
    carts = [Cart(p, CARTS[v]) for v, p in tracks if v in CARTS]
    while len(carts) > 1:
        for cart in sorted(carts, key=lambda c: (c.position[1], c.position[0])):
            if cart.crashed:
                continue
            cart.move(tracks)
            for other in carts:
                if other is not cart and other.position == cart.position:
                    cart.crashed = other.crashed = True
                    yield cart.position
        carts = [cart for cart in carts if not cart.crashed]

    yield carts[0].position


def part_one(data: ParsedData):
    x, y = next(crashes(data))
    return f"{x},{y}"


def part_two(data: ParsedData):
    *_, (x, y) = crashes(data)
    return f"{x},{y}"


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
