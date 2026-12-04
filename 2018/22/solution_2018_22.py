from functools import cache

from modules import Direction, List, dijkstra, ints
from modules.advent_of_code import solve

# Region types are rocky (0), wet (1) and narrow (2). Tools are numbered so that
# a tool can be used in a region exactly when its number differs from the type.
NEITHER, TORCH, GEAR = 0, 1, 2

ParsedData = tuple[int, int, int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return tuple(ints(data))


def cave(depth: int, target: tuple[int, int]):
    @cache
    def erosion(x: int, y: int) -> int:
        if (x, y) in ((0, 0), target):
            index = 0
        elif y == 0:
            index = x * 16807
        elif x == 0:
            index = y * 48271
        else:
            index = erosion(x - 1, y) * erosion(x, y - 1)
        return (index + depth) % 20183

    return lambda position: erosion(*position) % 3


def part_one(data: ParsedData):
    depth, *target = data
    region = cave(depth, tuple(target))
    return List(range(target[0] + 1)).cartesian(range(target[1] + 1)).map(region).sum()


def part_two(data: ParsedData):
    depth, *target = data
    region = cave(depth, tuple(target))

    def neighbors(state):
        position, tool = state
        for other in range(3):
            if other != tool and other != region(position):
                yield (position, other), 7
        for direction in Direction.orthogonal():
            x, y = direction.move(position)
            if x >= 0 and y >= 0 and tool != region((x, y)):
                yield ((x, y), tool), 1

    return dijkstra(((0, 0), TORCH), neighbors, lambda s: s == (tuple(target), TORCH))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
