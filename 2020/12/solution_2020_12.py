from dataclasses import dataclass, replace

from modules import Direction, List, lines, manhattan
from modules.advent_of_code import solve

COMPASS = {
    "N": Direction.Up,
    "E": Direction.Right,
    "S": Direction.Down,
    "W": Direction.Left,
}

Position = tuple[int, int]
ParsedData = List[tuple[str, int]]


@dataclass(frozen=True)
class Ship:
    position: Position
    # Where the ship goes on F: its heading in part one, the waypoint in part two.
    waypoint: Position
    # Whether N/E/S/W move the ship itself (part one) or the waypoint (part two).
    move_ship: bool


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: (line[0], int(line[1:])))


def turn(vector: Position, action: str, degrees: int) -> Position:
    """Rotate around the ship in steps of 90 degrees (y grows downwards)."""
    quarter = (lambda x, y: (-y, x)) if action == "R" else (lambda x, y: (y, -x))
    return List(range(degrees // 90)).reduce(lambda v, _: quarter(*v), vector)


def sail(ship: Ship, instruction: tuple[str, int]) -> Ship:
    action, value = instruction
    if action in COMPASS and ship.move_ship:
        return replace(ship, position=COMPASS[action].move(ship.position, value))
    if action in COMPASS:
        return replace(ship, waypoint=COMPASS[action].move(ship.waypoint, value))
    if action in "LR":
        return replace(ship, waypoint=turn(ship.waypoint, action, value))

    (x, y), (dx, dy) = ship.position, ship.waypoint
    return replace(ship, position=(x + dx * value, y + dy * value))


def part_one(data: ParsedData):
    ship = data.reduce(sail, Ship((0, 0), Direction.Right.value, move_ship=True))
    return manhattan(ship.position, (0, 0))


def part_two(data: ParsedData):
    ship = data.reduce(sail, Ship((0, 0), (10, -1), move_ship=False))
    return manhattan(ship.position, (0, 0))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
