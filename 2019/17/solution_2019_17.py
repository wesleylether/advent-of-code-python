from operator import mul

from modules import Direction, Grid, GridOrientation, List
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def camera(program: Intcode) -> Grid:
    return Grid.from_string(program.copy().ascii().strip())


def path(view: Grid) -> List[str]:
    """Turns and step counts that follow the whole scaffold: ["R", "8", "L", "4", ...]."""
    position = view.find("^")
    direction, moves = Direction.Up, List()
    while True:
        turns = (("L", direction.turn_left()), ("R", direction.turn_right()))
        turn = next((t for t in turns if view.get(t[1].move(position)) == "#"), None)
        if turn is None:
            return moves
        name, direction = turn
        steps = 0
        while view.get(direction.move(position)) == "#":
            position, steps = direction.move(position), steps + 1
        moves.extend([name, str(steps)])


def compress(moves: List[str], functions=()) -> tuple[list[str], tuple] | None:
    """Main routine and up to three functions (of at most 20 characters) for `moves`."""
    if not moves:
        return [], functions
    for name, function in zip("ABC", functions):
        if moves[: len(function)] == function:
            if found := compress(moves[len(function) :], functions):
                return [name, *found[0]], found[1]
    if len(functions) < 3:
        for length in range(2, len(moves) + 1, 2):
            function = moves[:length]
            if len(function.join(",")) > 20:
                break
            if found := compress(moves, (*functions, function)):
                return found
    return None


def part_one(data: ParsedData):
    view = camera(data)
    return (
        view.find_all("#")
        .filter(lambda p: view.adjacent(p, GridOrientation.Orthogonal).count("#") == 4)
        .star_map(mul)
        .sum()
    )


def part_two(data: ParsedData):
    main, functions = compress(path(camera(data)))
    robot = data.copy()
    robot.memory[0] = 2
    routines = [",".join(main), *(List(f).join(",") for f in functions), "n"]
    return robot.run(*map(ord, "\n".join(routines) + "\n")).last()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
