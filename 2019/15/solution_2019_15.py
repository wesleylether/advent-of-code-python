from modules import Direction, bfs
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

COMMANDS = {Direction.Up: 1, Direction.Down: 2, Direction.Left: 3, Direction.Right: 4}
WALL, OXYGEN = 0, 2

Position = tuple[int, int]
# The open positions of the area and where the oxygen system is.
ParsedData = tuple[set[Position], Position]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # Explore the whole area, with a copy of the droid for every position.
    droids = {(0, 0): Intcode.from_string(data)}
    oxygen = None

    def explore(position: Position):
        for direction, command in COMMANDS.items():
            target = direction.move(position)
            if target in droids:
                continue
            droid = droids[position].copy()
            status = droid.run(command).last()
            if status != WALL:
                droids[target] = droid
                if status == OXYGEN:
                    nonlocal oxygen
                    oxygen = target
                yield target

    for _ in bfs((0, 0), explore):
        pass

    return set(droids), oxygen


def distances(area: set[Position], start: Position):
    def neighbors(position: Position):
        moves = (direction.move(position) for direction in Direction.orthogonal())
        return (target for target in moves if target in area)

    return dict(bfs(start, neighbors))


def part_one(data: ParsedData):
    area, oxygen = data
    return distances(area, (0, 0))[oxygen]


def part_two(data: ParsedData):
    area, oxygen = data
    return max(distances(area, oxygen).values())


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
