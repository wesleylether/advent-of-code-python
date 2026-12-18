from math import inf

from modules import Grid, GridOrientation, List, bfs, blocks, min_cost_assignment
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


def part_one(data: ParsedData):
    return data.map(fewest_instructions).product()


# Answers
# ==========================================================================
solve(part_one, parse)
