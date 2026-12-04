from dataclasses import dataclass
from math import ceil

from modules import List, ints
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Item:
    cost: int
    damage: int = 0
    armor: int = 0


@dataclass(frozen=True)
class Fighter:
    hit_points: int
    damage: int
    armor: int
    cost: int = 0


ParsedData = Fighter

WEAPONS = List(
    [
        Item(8, damage=4),
        Item(10, damage=5),
        Item(25, damage=6),
        Item(40, damage=7),
        Item(74, damage=8),
    ]
)
ARMORS = List(
    [
        Item(13, armor=1),
        Item(31, armor=2),
        Item(53, armor=3),
        Item(75, armor=4),
        Item(102, armor=5),
    ]
)
RINGS = List(
    [
        Item(25, damage=1),
        Item(50, damage=2),
        Item(100, damage=3),
        Item(20, armor=1),
        Item(40, armor=2),
        Item(80, armor=3),
    ]
)


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Fighter(*ints(data))


def equip(items: List[Item]) -> Fighter:
    return Fighter(
        hit_points=100,
        damage=items.map(lambda item: item.damage).sum(),
        armor=items.map(lambda item: item.armor).sum(),
        cost=items.map(lambda item: item.cost).sum(),
    )


def players() -> List[Fighter]:
    """Exactly 1 weapon, 0-1 armor and 0-2 rings."""
    armors = List([List()]) + ARMORS.combinations(1)
    rings = List([List()]) + RINGS.combinations(1) + RINGS.combinations(2)
    return WEAPONS.cartesian(armors, rings).star_map(
        lambda weapon, armor, ring: equip(List([weapon]) + armor + ring)
    )


def wins(player: Fighter, boss: Fighter) -> bool:
    turns_to_win = ceil(boss.hit_points / max(1, player.damage - boss.armor))
    turns_to_lose = ceil(player.hit_points / max(1, boss.damage - player.armor))
    return turns_to_win <= turns_to_lose


def part_one(data: ParsedData):
    return (
        players().filter(lambda player: wins(player, data)).map(lambda p: p.cost).min()
    )


def part_two(data: ParsedData):
    return (
        players()
        .filter(lambda player: not wins(player, data))
        .map(lambda p: p.cost)
        .max()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
