from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(str.split).map(lambda parts: (parts[0], int(parts[1])))


def part_one(data: ParsedData):
    position = data.filter(lambda c: c[0] == "forward").map(lambda c: c[1]).sum()
    depth = data.map(lambda c: {"down": c[1], "up": -c[1]}.get(c[0], 0)).sum()
    return position * depth


def part_two(data: ParsedData):
    def move(state, command):
        position, depth, aim = state
        action, x = command
        if action == "forward":
            return position + x, depth + aim * x, aim
        return position, depth, aim + (x if action == "down" else -x)

    position, depth, _ = data.reduce(move, (0, 0, 0))
    return position * depth


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
