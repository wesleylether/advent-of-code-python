from dataclasses import dataclass
from heapq import heappop, heappush

from modules import List, ints, lines, manhattan
from modules.advent_of_code import solve

Position = tuple[int, int, int]


@dataclass(frozen=True)
class Nanobot:
    position: Position
    radius: int

    def in_range(self, position: Position) -> bool:
        return manhattan(self.position, position) <= self.radius

    def reaches_cube(self, corner: Position, size: int) -> bool:
        return self.in_range(closest_in_cube(self.position, corner, size))


ParsedData = List[Nanobot]


def closest_in_cube(position: Position, corner: Position, size: int) -> Position:
    """The point of the cube from `corner` with sides `size` closest to `position`."""
    return tuple(min(max(p, low), low + size - 1) for p, low in zip(position, corner))


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda n: Nanobot(tuple(n[:3]), n[3]))


def part_one(data: ParsedData):
    strongest = data.max(key=lambda bot: bot.radius)
    return data.count_if(lambda bot: strongest.in_range(bot.position))


def part_two(data: ParsedData):
    # Split space into ever smaller cubes, always looking further into the cube
    # that the most bots reach (then closest to the origin, then the smallest).
    size = (
        1 << max(abs(c) + bot.radius for bot in data for c in bot.position).bit_length()
    )
    corner = (-size, -size, -size)
    size *= 2

    def entry(corner: Position, size: int):
        bots = data.count_if(lambda bot: bot.reaches_cube(corner, size))
        distance = manhattan(closest_in_cube((0, 0, 0), corner, size), (0, 0, 0))
        return -bots, distance, size, corner

    queue = [entry(corner, size)]
    while queue:
        _, distance, size, corner = heappop(queue)
        if size == 1:
            return distance
        half = size // 2
        for dx, dy, dz in List([0, half]).cartesian(repeat=3):
            x, y, z = corner
            heappush(queue, entry((x + dx, y + dy, z + dz), half))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
