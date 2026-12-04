from modules import Direction, Grid, restore_first_line
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(restore_first_line(data))


def on_path(diagram: Grid, position: tuple[int, int]) -> bool:
    return diagram.get(position) not in (None, " ")


def follow(diagram: Grid) -> tuple[str, int]:
    """Letters seen on the path and the number of steps it takes."""
    position = (diagram.rows()[0].index("|"), 0)
    direction, letters, steps = Direction.Down, "", 0
    while on_path(diagram, position):
        cell = diagram[position]
        if cell.isalpha():
            letters += cell
        elif cell == "+":
            direction = next(
                turn
                for turn in (direction.turn_left(), direction.turn_right())
                if on_path(diagram, turn.move(position))
            )
        position = direction.move(position)
        steps += 1

    return letters, steps


def part_one(data: ParsedData):
    return follow(data)[0]


def part_two(data: ParsedData):
    return follow(data)[1]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
