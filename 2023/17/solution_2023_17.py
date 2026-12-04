from modules import Direction, Grid, GridValueType, dijkstra
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data, GridValueType.Int)


def least_heat_loss(city: Grid, least: int, most: int) -> int:
    """A crucible moves `least` to `most` blocks straight, then has to turn."""
    goal = (city.width - 1, city.height - 1)

    def moves(state):
        position, direction = state
        turns = (
            (direction.turn_left(), direction.turn_right())
            if direction
            else (Direction.Right, Direction.Down)
        )
        for turned in turns:
            loss, target = 0, position
            for steps in range(1, most + 1):
                target = turned.move(target)
                if target not in city:
                    break
                loss += city[target]
                if steps >= least:
                    yield (target, turned), loss

    return dijkstra(((0, 0), None), moves, lambda state: state[0] == goal)


def part_one(data: ParsedData):
    return least_heat_loss(data, 1, 3)


def part_two(data: ParsedData):
    return least_heat_loss(data, 4, 10)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
