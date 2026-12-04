from modules import Direction, Grid, List
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def word(grid: Grid, position, direction: Direction, length: int) -> str:
    return "".join(
        grid.get(direction.move(position, step), "") for step in range(length)
    )


def is_x_mas(grid: Grid, position) -> bool:
    diagonals = (
        (Direction.UpLeft, Direction.DownRight),
        (Direction.UpRight, Direction.DownLeft),
    )
    return List(diagonals).all(
        lambda diagonal: List(diagonal)
        .map(lambda direction: grid.get(direction.move(position), ""))
        .join()
        in ("MS", "SM")
    )


def part_one(data: ParsedData):
    return (
        data.find_all("X")
        .cartesian(List(Direction))
        .star_count_if(lambda position, d: word(data, position, d, 4) == "XMAS")
    )


def part_two(data: ParsedData):
    return data.find_all("A").count_if(lambda position: is_x_mas(data, position))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
