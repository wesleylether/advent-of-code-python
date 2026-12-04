from dataclasses import dataclass

from modules import Direction, List, ints, lines, shortest_distance
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Node:
    position: tuple[int, int]
    size: int
    used: int
    avail: int


ParsedData = List[Node]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .filter(lambda line: line.startswith("/dev/grid"))
        .map(ints)
        .map(lambda n: Node((n[0], n[1]), n[2], n[3], n[4]))
    )


def part_one(data: ParsedData):
    return data.cartesian(data).star_count_if(
        lambda a, b: a != b and 0 < a.used <= b.avail
    )


def part_two(data: ParsedData):
    # Walk the empty node in front of the goal data, then every step left
    # costs one move of the data plus four to bring the empty node around.
    empty = data.find(lambda node: node.used == 0)
    open_nodes = (
        data.filter(lambda node: node.used <= empty.size)
        .map(lambda node: node.position)
        .to_set()
    )
    width = data.map(lambda node: node.position[0]).max()
    to_goal = shortest_distance(
        empty.position,
        lambda position: List(Direction.orthogonal())
        .map(lambda direction: direction.move(position))
        .filter(lambda target: target in open_nodes),
        lambda position: position == (width - 1, 0),
    )
    return to_goal + 1 + 5 * (width - 1)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
