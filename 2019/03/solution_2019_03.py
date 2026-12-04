from modules import Direction, List, lines, manhattan
from modules.advent_of_code import solve

STEPS = {
    "U": Direction.Up,
    "R": Direction.Right,
    "D": Direction.Down,
    "L": Direction.Left,
}

Position = tuple[int, int]
ParsedData = List[List[tuple[Direction, int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda wire: List(wire.split(",")).map(lambda s: (STEPS[s[0]], int(s[1:])))
    )


def trace(wire: List[tuple[Direction, int]]) -> dict[Position, int]:
    """Every position the wire visits with the steps it takes to get there first."""
    position, steps, visited = (0, 0), 0, {}
    for direction, length in wire:
        for _ in range(length):
            position, steps = direction.move(position), steps + 1
            visited.setdefault(position, steps)

    return visited


def crossings(data: ParsedData) -> tuple[List[Position], dict, dict]:
    first, second = data.map(trace)
    return List(first.keys() & second.keys()), first, second


def part_one(data: ParsedData):
    crossed, _, _ = crossings(data)
    return crossed.map(lambda position: manhattan(position, (0, 0))).min()


def part_two(data: ParsedData):
    crossed, first, second = crossings(data)
    return crossed.map(lambda position: first[position] + second[position]).min()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
