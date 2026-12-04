from dataclasses import dataclass
from itertools import count

from modules import Direction, Grid, List, bfs
from modules.advent_of_code import solve

Position = tuple[int, int]
# Reading order is top to bottom, then left to right; these offsets keep it.
STEPS = [Direction.Up, Direction.Left, Direction.Right, Direction.Down]


@dataclass
class Unit:
    kind: str
    position: Position
    hp: int = 200
    attack: int = 3


ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def reading_order(position: Position) -> tuple[int, int]:
    return position[1], position[0]


def adjacent(position: Position) -> List[Position]:
    return List(STEPS).map(lambda direction: direction.move(position))


def next_step(walls: set, units: list[Unit], unit: Unit) -> Position | None:
    occupied = {other.position for other in units if other.hp > 0} - {unit.position}
    blocked = walls | occupied
    targets = {
        square
        for enemy in units
        if enemy.hp > 0 and enemy.kind != unit.kind
        for square in adjacent(enemy.position)
        if square not in blocked
    }

    def neighbors(position):
        return adjacent(position).filter(lambda p: p not in blocked)

    reachable = List(bfs(unit.position, neighbors)).star_filter(
        lambda p, _: p in targets
    )
    if not reachable:
        return None

    nearest = reachable.min(key=lambda r: (r[1], reading_order(r[0])))
    distances = dict(bfs(nearest[0], neighbors))
    return (
        neighbors(unit.position)
        .filter(lambda p: p in distances)
        .min(key=lambda p: (distances[p], reading_order(p)))
    )


def battle(
    grid: Grid, elf_attack: int = 3, elves_must_live: bool = False
) -> int | None:
    """Outcome of the battle; None when an elf dies while `elves_must_live`."""
    walls = set(grid.find_all("#"))
    units = [
        Unit(kind, position, attack=elf_attack if kind == "E" else 3)
        for kind, position in grid
        if kind in "EG"
    ]
    for rounds in count():
        for unit in sorted(units, key=lambda u: reading_order(u.position)):
            if unit.hp <= 0:
                continue
            enemies = [u for u in units if u.hp > 0 and u.kind != unit.kind]
            if not enemies:
                return rounds * sum(u.hp for u in units if u.hp > 0)

            in_range = lambda: [
                e for e in enemies if e.position in adjacent(unit.position)
            ]
            if not in_range() and (step := next_step(walls, units, unit)):
                unit.position = step

            if in_range():
                target = min(
                    in_range(), key=lambda e: (e.hp, reading_order(e.position))
                )
                target.hp -= unit.attack
                if elves_must_live and target.kind == "E" and target.hp <= 0:
                    return None


def part_one(data: ParsedData):
    return battle(data)


def part_two(data: ParsedData):
    outcomes = (battle(data, attack, elves_must_live=True) for attack in count(4))
    return next(outcome for outcome in outcomes if outcome is not None)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
