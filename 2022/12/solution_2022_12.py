from modules import Grid, GridOrientation, shortest_distance
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def height(cell: str) -> int:
    return ord({"S": "a", "E": "z"}.get(cell, cell))


def steps_down(heightmap: Grid, is_goal) -> int:
    """Walk backwards from E: a step may go down at most one level."""

    def neighbors(position):
        return [
            neighbor
            for value, neighbor in heightmap.neighbors(
                position, GridOrientation.Orthogonal
            )
            if height(heightmap[position]) - height(value) <= 1
        ]

    return shortest_distance(heightmap.find("E"), neighbors, is_goal)


def part_one(data: ParsedData):
    return steps_down(data, lambda position: data[position] == "S")


def part_two(data: ParsedData):
    return steps_down(data, lambda position: height(data[position]) == ord("a"))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
