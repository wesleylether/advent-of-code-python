from modules import Direction, List, manhattan
from modules.advent_of_code import solve

ParsedData = List[tuple[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip().split(", ")).map(lambda step: (step[0], int(step[1:])))


def walk(instructions: ParsedData) -> List[tuple[int, int]]:
    position, direction = (0, 0), Direction.Up
    visited = List([position])
    for turn, blocks in instructions:
        direction = direction.turn_left() if turn == "L" else direction.turn_right()
        for _ in range(blocks):
            position = direction.move(position)
            visited.append(position)

    return visited


def part_one(data: ParsedData):
    return manhattan(walk(data).last(), (0, 0))


def part_two(data: ParsedData):
    return manhattan(walk(data).first_repeat(), (0, 0))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
