import re
from dataclasses import dataclass, replace
from itertools import count

from modules import List, blocks, ints, lines
from modules.advent_of_code import solve


@dataclass
class Group:
    army: str
    units: int
    hp: int
    damage: int
    attack_type: str
    initiative: int
    weak: frozenset[str]
    immune: frozenset[str]

    @property
    def power(self) -> int:
        return self.units * self.damage

    def damage_to(self, other: "Group") -> int:
        if self.attack_type in other.immune:
            return 0
        return self.power * (2 if self.attack_type in other.weak else 1)


ParsedData = List[Group]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def group(army: str, line: str) -> Group:
        units, hp, damage, initiative = ints(line)
        traits = {
            kind: frozenset(re.findall(r"\w+", names))
            for kind, names in re.findall(r"(weak|immune) to ([\w, ]+)", line)
        }
        return Group(
            army,
            units,
            hp,
            damage,
            re.search(r"(\w+) damage", line)[1],
            initiative,
            traits.get("weak", frozenset()),
            traits.get("immune", frozenset()),
        )

    return (
        blocks(data)
        .map(
            lambda block: lines(block)[1:].map(lambda l: group(block.split(":")[0], l))
        )
        .chain()
    )


def select_targets(groups: list[Group]) -> dict[int, Group]:
    targets: dict[int, Group] = {}
    for group in sorted(groups, key=lambda g: (g.power, g.initiative), reverse=True):
        options = [
            enemy
            for enemy in groups
            if enemy.army != group.army
            and enemy not in targets.values()
            and group.damage_to(enemy) > 0
        ]
        if options:
            targets[id(group)] = max(
                options, key=lambda e: (group.damage_to(e), e.power, e.initiative)
            )

    return targets


def fight(groups: ParsedData, boost: int = 0) -> tuple[str, int] | None:
    """Winning army and its units left, or None when the fight is a stalemate."""
    groups = [
        replace(g, damage=g.damage + (boost if g.army == "Immune System" else 0))
        for g in groups
    ]
    while len({group.army for group in groups}) > 1:
        targets = select_targets(groups)
        killed = 0
        for group in sorted(groups, key=lambda g: g.initiative, reverse=True):
            if group.units > 0 and id(group) in targets:
                target = targets[id(group)]
                losses = min(group.damage_to(target) // target.hp, target.units)
                target.units -= losses
                killed += losses
        if killed == 0:
            return None
        groups = [group for group in groups if group.units > 0]

    return groups[0].army, sum(group.units for group in groups)


def part_one(data: ParsedData):
    return fight(data)[1]


def part_two(data: ParsedData):
    outcomes = (fight(data, boost) for boost in count(1))
    return next(
        units for army, units in filter(None, outcomes) if army == "Immune System"
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
