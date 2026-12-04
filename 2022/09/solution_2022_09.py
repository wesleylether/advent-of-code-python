from modules import Direction, List, lines
from modules.advent_of_code import solve

STEPS = {
    "U": Direction.Up,
    "R": Direction.Right,
    "D": Direction.Down,
    "L": Direction.Left,
}

ParsedData = List[Direction]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # One direction per single step of the head.
    return lines(data).map(str.split).map(lambda m: [STEPS[m[0]]] * int(m[1])).chain()


def follow(knot: tuple[int, int], leader: tuple[int, int]) -> tuple[int, int]:
    dx, dy = leader[0] - knot[0], leader[1] - knot[1]
    if abs(dx) <= 1 and abs(dy) <= 1:
        return knot
    return knot[0] + (dx > 0) - (dx < 0), knot[1] + (dy > 0) - (dy < 0)


def tail_visits(moves: ParsedData, knots: int) -> int:
    rope, visited = [(0, 0)] * knots, {(0, 0)}
    for direction in moves:
        rope[0] = direction.move(rope[0])
        for i in range(1, knots):
            rope[i] = follow(rope[i], rope[i - 1])
        visited.add(rope[-1])
    return len(visited)


def part_one(data: ParsedData):
    return tail_visits(data, 2)


def part_two(data: ParsedData):
    return tail_visits(data, 10)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
