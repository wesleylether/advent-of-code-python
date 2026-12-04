from modules import Direction, Grid, restore_first_line, shortest_distance
from modules.advent_of_code import solve

Position = tuple[int, int]
ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(restore_first_line(data))


def portals(maze: Grid) -> dict[Position, tuple[str, int]]:
    """Every open tile next to a portal label, with the label and +1 (inner) or -1 (outer)."""
    found = {}
    for value, position in maze:
        if value != ".":
            continue
        for direction in Direction.orthogonal():
            first = direction.move(position)
            second = direction.move(first)
            if str(maze.get(first)).isupper():
                if direction in (Direction.Up, Direction.Left):
                    label = maze[second] + maze[first]
                else:
                    label = maze[first] + maze[second]
                x, y = position
                outer = x in (2, maze.width - 3) or y in (2, maze.height - 3)
                found[position] = label, -1 if outer else 1

    return found


def shortest_path(maze: Grid, recursive: bool) -> int:
    labels = portals(maze)
    partner = {
        position: other
        for position, (label, _) in labels.items()
        for other, (other_label, _) in labels.items()
        if label == other_label and position != other
    }
    by_label = {label: position for position, (label, _) in labels.items()}

    def neighbors(state):
        position, level = state
        for direction in Direction.orthogonal():
            target = direction.move(position)
            if maze.get(target) == ".":
                yield target, level
        if position in partner:
            change = labels[position][1] if recursive else 0
            if level + change >= 0:
                yield partner[position], level + change

    return shortest_distance(
        (by_label["AA"], 0), neighbors, lambda s: s == (by_label["ZZ"], 0)
    )


def part_one(data: ParsedData):
    return shortest_path(data, recursive=False)


def part_two(data: ParsedData):
    return shortest_path(data, recursive=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
