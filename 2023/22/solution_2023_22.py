from dataclasses import dataclass

from modules import List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Brick:
    cubes: frozenset[tuple[int, int, int]]

    @property
    def bottom(self) -> int:
        return min(z for _, _, z in self.cubes)

    def lowered(self, dz: int) -> "Brick":
        return Brick(frozenset((x, y, z - dz) for x, y, z in self.cubes))


@dataclass(frozen=True)
class Stack:
    bricks: tuple[Brick, ...]
    supports: dict[int, set[int]]  # brick -> the bricks resting on it
    supported_by: dict[int, set[int]]  # brick -> the bricks it rests on


ParsedData = Stack


# Start coding here
# ==========================================================================
def brick(line: str) -> Brick:
    x1, y1, z1, x2, y2, z2 = ints(line)
    return Brick(
        frozenset(
            (x, y, z)
            for x in range(x1, x2 + 1)
            for y in range(y1, y2 + 1)
            for z in range(z1, z2 + 1)
        )
    )


def parse(data) -> ParsedData:
    falling = lines(data).map(brick).sort(key=lambda brick: brick.bottom)
    owner, settled = {}, []
    for index, current in enumerate(falling):
        drop = 0
        while current.bottom - drop > 1 and not any(
            (x, y, z - drop - 1) in owner for x, y, z in current.cubes
        ):
            drop += 1
        current = current.lowered(drop)
        settled.append(current)
        owner |= {cube: index for cube in current.cubes}

    supports = {index: set() for index in range(len(settled))}
    supported_by = {index: set() for index in range(len(settled))}
    for index, current in enumerate(settled):
        for x, y, z in current.cubes:
            below = owner.get((x, y, z - 1), index)
            if below != index:
                supports[below].add(index)
                supported_by[index].add(below)
    return Stack(tuple(settled), supports, supported_by)


def falls(stack: Stack, removed: int) -> int:
    """How many other bricks fall when `removed` is disintegrated."""
    fallen = {removed}
    for index in sorted(range(len(stack.bricks)), key=lambda i: stack.bricks[i].bottom):
        below = stack.supported_by[index]
        if below and below <= fallen:
            fallen.add(index)
    return len(fallen) - 1


def part_one(data: ParsedData):
    return List(data.supports).count_if(
        lambda index: all(
            len(data.supported_by[above]) > 1 for above in data.supports[index]
        )
    )


def part_two(data: ParsedData):
    return List(data.supports).map(lambda index: falls(data, index)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
