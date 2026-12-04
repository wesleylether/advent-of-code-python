from modules.advent_of_code import solve
from year_modules.intcode import Intcode

BLOCK, PADDLE, BALL = 2, 3, 4

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def part_one(data: ParsedData):
    return data.copy().run()[2::3].count(BLOCK)


def part_two(data: ParsedData):
    game = data.copy()
    game.memory[0] = 2
    joystick, score, paddle, ball = 0, 0, 0, 0
    while not game.halted:
        output = game.run(joystick)
        for x, y, tile in output.chunk(3):
            if (x, y) == (-1, 0):
                score = tile
            elif tile == PADDLE:
                paddle = x
            elif tile == BALL:
                ball = x
        joystick = (ball > paddle) - (ball < paddle)

    return score


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
