from collections import defaultdict

from modules import Direction, List, bfs
from modules.advent_of_code import solve

STEPS = {
    "N": Direction.Up,
    "E": Direction.Right,
    "S": Direction.Down,
    "W": Direction.Left,
}

Position = tuple[int, int]
# Every room with the rooms it has doors to.
ParsedData = dict[Position, set[Position]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    doors = defaultdict(set)
    position, branches = (0, 0), []
    for char in data.strip()[1:-1]:
        if char in STEPS:
            room = STEPS[char].move(position)
            doors[position].add(room)
            doors[room].add(position)
            position = room
        elif char == "(":
            branches.append(position)
        elif char == "|":
            position = branches[-1]
        elif char == ")":
            position = branches.pop()

    return doors


def distances(doors: ParsedData) -> List[int]:
    return List(bfs((0, 0), doors.get)).map(lambda room: room[1])


def part_one(data: ParsedData):
    return distances(data).max()


def part_two(data: ParsedData):
    return distances(data).count_if(lambda distance: distance >= 1000)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
