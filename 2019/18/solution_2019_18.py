from collections import deque

from modules import Grid, GridOrientation, dijkstra
from modules.advent_of_code import solve

Position = tuple[int, int]
# From every start or key: the keys it reaches, with distance and doors on the way.
Routes = dict[Position, list[tuple[str, Position, int, frozenset[str]]]]

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def routes_from(vault: Grid, start: Position):
    queue, seen = deque([(start, 0, frozenset())]), {start}
    while queue:
        position, distance, doors = queue.popleft()
        cell = vault[position]
        if cell.islower() and position != start:
            yield cell, position, distance, doors
        if cell.isupper():
            doors = doors | {cell.lower()}
        for value, neighbor in vault.neighbors(position, GridOrientation.Orthogonal):
            if value != "#" and neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, distance + 1, doors))


def collect_keys(vault: Grid) -> int:
    starts = tuple(vault.find_all("@"))
    points = [*starts, *(p for v, p in vault if v.islower())]
    routes: Routes = {point: list(routes_from(vault, point)) for point in points}
    keys = sum(value.islower() for value in vault.values())

    def neighbors(state):
        robots, collected = state
        for i, robot in enumerate(robots):
            for key, position, distance, doors in routes[robot]:
                if key not in collected and doors <= collected:
                    moved = (*robots[:i], position, *robots[i + 1 :])
                    yield (moved, collected | {key}), distance

    return dijkstra((starts, frozenset()), neighbors, lambda s: len(s[1]) == keys)


def part_one(data: ParsedData):
    return collect_keys(data)


def part_two(data: ParsedData):
    vault = data.copy()
    x, y = vault.find("@")
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            vault[x + dx, y + dy] = "@" if dx and dy else "#"
    return collect_keys(vault)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
