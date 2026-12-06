from collections import defaultdict, deque
from itertools import product

from modules import List, bfs
from modules.advent_of_code import solve

ParsedData = defaultdict[int, set]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    graph = defaultdict(set)
    for line in data.splitlines():
        a, rest = line.split("-")
        for b in rest.split(","):
            graph[int(a)].add(int(b))
            graph[int(b)].add(int(a))
    return graph


def part_one(data: ParsedData):
    corners = [c for c in data if len(data[c]) == 2]
    seen = set(corners)
    queue = deque(corners)
    middle = None
    while queue:
        middle = queue.popleft()
        for m in data[middle]:
            if m not in seen:
                seen.add(m)
                queue.append(m)
    return middle


def grid_positions(graph: ParsedData) -> dict[int, tuple[int, int]]:
    """Row and column of every light, from the BFS distances to two corners on one edge."""
    edge = round(len(graph) ** 0.5) - 1
    corners = List(graph).filter(lambda n: len(graph[n]) == 2)
    from_a = dict(bfs(corners.first(), lambda n: graph[n]))
    from_b = dict(bfs(corners.find(lambda n: from_a[n] == edge), lambda n: graph[n]))
    return {
        n: ((from_a[n] + from_b[n] - edge) // 2, (from_a[n] - from_b[n] + edge) // 2)
        for n in graph
    }


def orient(pos: tuple[int, int], swap: bool, sx: int, sy: int) -> tuple[int, int]:
    """One of the 8 rotations and flips of a position."""
    r, c = pos[::-1] if swap else pos
    return sx * r, sy * c


def offsets(positions: dict, anchors: dict, orientation: tuple) -> set:
    """The shifts that move the oriented anchor lights onto their coordinates."""
    return {
        (x - ox, y - oy)
        for light, (x, y) in anchors.items()
        for ox, oy in [orient(positions[light], *orientation)]
    }


def part_two(data: ParsedData, anchors: dict, target: int) -> str:
    positions = grid_positions(data)
    orientation = List(product((False, True), (1, -1), (1, -1))).find(
        lambda o: len(offsets(positions, anchors, o)) == 1
    )
    ((dx, dy),) = offsets(positions, anchors, orientation)
    x, y = orient(positions[target], *orientation)
    return f"{x + dx},{y + dy}"


# Answers
# ==========================================================================
solve(part_one, parse)
solve(
    part_two,
    parse,
    anchors={1: (47, 30), 2: (29, 59), 3: (56, 35)},
    target=2026,
)
