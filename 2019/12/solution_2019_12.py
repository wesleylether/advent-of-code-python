from math import lcm

from modules import List, find_cycle, ints, lines
from modules.advent_of_code import solve

# One axis of all moons: (positions, velocities).
Axis = tuple[tuple[int, ...], tuple[int, ...]]
ParsedData = List[Axis]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # The axes do not influence each other, so simulate them separately.
    positions = lines(data).map(ints).transpose()
    return positions.map(lambda axis: (tuple(axis), (0,) * len(axis)))


def step(axis: Axis) -> Axis:
    positions, velocities = axis
    velocities = tuple(
        v + sum((o > p) - (o < p) for o in positions)
        for p, v in zip(positions, velocities)
    )
    return tuple(p + v for p, v in zip(positions, velocities)), velocities


def part_one(data: ParsedData, steps=1000):
    axes = data.map(lambda axis: List(range(steps)).reduce(lambda a, _: step(a), axis))
    positions = axes.map(lambda axis: axis[0]).transpose()
    velocities = axes.map(lambda axis: axis[1]).transpose()
    return (
        positions.zip(velocities)
        .star_map(lambda p, v: sum(map(abs, p)) * sum(map(abs, v)))
        .sum()
    )


def part_two(data: ParsedData):
    # Every step can be undone, so each axis cycles back to its start.
    return lcm(*data.map(lambda axis: find_cycle(axis, step)[1]))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
