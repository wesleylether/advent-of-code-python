from modules import Direction, Grid, List, lines
from modules.advent_of_code import solve

ParsedData = List[str]

SQUARE = "123\n456\n789"
DIAMOND = "  1  \n 234 \n56789\n ABC \n  D  "
MOVES = {
    "U": Direction.Up,
    "R": Direction.Right,
    "D": Direction.Down,
    "L": Direction.Left,
}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def move(keypad: Grid, position: tuple[int, int], step: str) -> tuple[int, int]:
    target = MOVES[step].move(position)
    return target if keypad.get(target, " ") != " " else position


def code(instructions: ParsedData, layout: str) -> str:
    keypad = Grid.from_string(layout)
    return (
        instructions.accumulate(
            lambda position, line: List(line).reduce(
                lambda p, step: move(keypad, p, step), position
            ),
            keypad.find("5"),
        )[1:]
        .map(lambda position: keypad[position])
        .join()
    )


def part_one(data: ParsedData):
    return code(data, SQUARE)


def part_two(data: ParsedData):
    return code(data, DIAMOND)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
