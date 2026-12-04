from modules import Direction, Grid
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def paint(program: Intcode, start: int) -> dict[tuple[int, int], int]:
    robot, hull = program.copy(), {(0, 0): start}
    position, direction = (0, 0), Direction.Up
    while not robot.halted:
        color, turn = robot.run(hull.get(position, 0))
        hull[position] = color
        direction = direction.turn_right() if turn else direction.turn_left()
        position = direction.move(position)

    return hull


def part_one(data: ParsedData):
    return len(paint(data, 0))


def part_two(data: ParsedData):
    white = [position for position, color in paint(data, 1).items() if color]
    return f"\n{Grid.from_points(white)}"


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
