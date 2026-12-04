from modules import Direction, Grid, List, blocks
from modules.advent_of_code import solve

ParsedData = tuple[str, List[Direction]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    warehouse, moves = blocks(data)
    return warehouse, List(moves.replace("\n", "")).map(Direction.from_arrow)


def widen(warehouse: str) -> str:
    return (
        warehouse.replace("#", "##")
        .replace("O", "[]")
        .replace(".", "..")
        .replace("@", "@.")
    )


def boxes_to_push(grid: Grid, robot, direction: Direction) -> List | None:
    """Positions that move along with the robot, or None when a wall blocks."""
    pushed, frontier = List([robot]), List([robot])
    while frontier:
        ahead = frontier.map(direction.move).filter(lambda p: p not in pushed)
        if ahead.any(lambda p: grid[p] == "#"):
            return None

        ahead = ahead.filter(lambda p: grid[p] in "O[]")
        if direction in (Direction.Up, Direction.Down):
            ahead += ahead.filter(lambda p: grid[p] == "[").map(Direction.Right.move)
            ahead += ahead.filter(lambda p: grid[p] == "]").map(Direction.Left.move)

        frontier = ahead.unique()
        pushed += frontier.filter(lambda p: p not in pushed)

    return pushed


def move(grid: Grid, robot, direction: Direction):
    pushed = boxes_to_push(grid, robot, direction)
    if pushed is None:
        return robot

    cells = pushed.map(lambda p: (direction.move(p), grid[p]))
    for position in pushed:
        grid[position] = "."
    for position, cell in cells:
        grid[position] = cell

    return direction.move(robot)


def gps_sum(warehouse: str, moves: List[Direction], box: str) -> int:
    grid = Grid.from_string(warehouse)
    moves.reduce(
        lambda robot, direction: move(grid, robot, direction), grid.search("@")
    )
    return grid.find_all(box).star_map(lambda x, y: 100 * y + x).sum()


def part_one(data: ParsedData):
    warehouse, moves = data
    return gps_sum(warehouse, moves, "O")


def part_two(data: ParsedData):
    warehouse, moves = data
    return gps_sum(widen(warehouse), moves, "[")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
