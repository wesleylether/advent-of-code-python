from modules import Direction, Grid, GridValueType, List
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data, GridValueType.Int)


def lines_of_sight(forest: Grid, position: tuple[int, int]) -> List[List[int]]:
    """The trees seen from `position` in each direction, nearest first."""

    def look(direction: Direction) -> List[int]:
        trees, current = List(), direction.move(position)
        while current in forest:
            trees.append(forest[current])
            current = direction.move(current)
        return trees

    return List(Direction.orthogonal()).map(look)


def viewing_distance(height: int, trees: List[int]) -> int:
    blocking = trees.find(lambda tree: tree >= height)
    return len(trees) if blocking is None else trees.index(blocking) + 1


def part_one(data: ParsedData):
    return data.count(
        lambda height, position: lines_of_sight(data, position).any(
            lambda trees: trees.all(lambda tree: tree < height)
        )
    )


def part_two(data: ParsedData):
    return max(
        lines_of_sight(data, position)
        .map(lambda trees: viewing_distance(height, trees))
        .product()
        for height, position in data
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
