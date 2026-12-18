from math import inf

from modules import (
    Direction,
    Grid,
    GridOrientation,
    List,
    a_star,
    bfs,
    blocks,
    min_cost_assignment,
)
from modules.advent_of_code import solve

ParsedData = List[Grid]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return blocks(data).map(Grid.from_string)


def distances(region: Grid, start) -> dict:
    """Steps from `start` to every tile a robot can reach (other robots ignored)."""
    return dict(
        bfs(
            start,
            lambda pos: [
                p
                for value, p in region.neighbors(pos, GridOrientation.Orthogonal)
                if value != "#"
            ],
        )
    )


def fewest_instructions(region: Grid) -> int:
    """Fewest moves to put every robot in its own shelter.

    Robots are interchangeable, so when two would get in each other's way they can
    swap roles instead of waiting: the answer is the cheapest robot-shelter matching.
    """
    shelters = region.find_all("S")
    return min_cost_assignment(
        region.find_all("@")
        .map(lambda robot: distances(region, robot))
        .map(lambda reach: shelters.map(lambda shelter: reach.get(shelter, inf)))
    )


def move(region: Grid, robots: tuple, direction: Direction) -> tuple:
    """Every robot takes a step in `direction`, unless a crystal is in the way."""
    return tuple(
        robot if region[direction.move(robot)] == "#" else direction.move(robot)
        for robot in robots
    )


def fewest_broadcasts(region: Grid) -> int:
    """Fewest instructions to all robots at once until each is in a shelter.

    Every robot has its own part of the region, so they never meet. An instruction moves
    each robot at most one step, so the robot furthest from a shelter is a lower bound.
    """
    to_shelter = {}
    for shelter in region.find_all("S"):
        for pos, steps in distances(region, shelter).items():
            to_shelter[pos] = min(steps, to_shelter.get(pos, steps))
    return a_star(
        tuple(region.find_all("@")),
        lambda robots: [
            (move(region, robots, direction), 1) for direction in Direction.orthogonal()
        ],
        lambda robots: all(region[robot] == "S" for robot in robots),
        lambda robots: max(to_shelter[robot] for robot in robots),
    )


def part_one(data: ParsedData):
    return data.map(fewest_instructions).product()


def part_two(data: ParsedData):
    return data.map(fewest_broadcasts).product()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
