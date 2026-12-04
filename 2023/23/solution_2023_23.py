from modules import Grid, GridOrientation, List
from modules.advent_of_code import solve

ParsedData = Grid

SLOPES = {"^": (0, -1), ">": (1, 0), "v": (0, 1), "<": (-1, 0)}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def steps(trails: Grid, position, slippery: bool) -> List[tuple[int, int]]:
    x, y = position
    tile = trails[position]
    if slippery and tile in SLOPES:
        dx, dy = SLOPES[tile]
        return List([(x + dx, y + dy)])
    return (
        List(trails.neighbors(position, GridOrientation.Orthogonal))
        .filter(lambda item: item[0] != "#")
        .map(lambda item: item[1])
    )


def junctions(trails: Grid, slippery: bool) -> dict:
    """The trails as a graph between crossings: {junction: {junction: length}}."""
    start, end = (1, 0), (trails.width - 2, trails.height - 1)
    nodes = {start, end} | {
        position
        for tile, position in trails
        if tile != "#" and len(steps(trails, position, False)) > 2
    }
    graph = {node: {} for node in nodes}
    for node in nodes:
        for first in steps(trails, node, slippery):
            previous, position, length = node, first, 1
            while position not in nodes:
                ahead = steps(trails, position, slippery).filter(
                    lambda p: p != previous
                )
                if not ahead:
                    break
                previous, position, length = position, ahead[0], length + 1
            else:
                graph[node][position] = max(graph[node].get(position, 0), length)
    return graph


def longest_hike(trails: Grid, slippery: bool) -> int:
    graph = junctions(trails, slippery)
    start, end = (1, 0), (trails.width - 2, trails.height - 1)
    index = {node: 1 << i for i, node in enumerate(graph)}
    edges = {
        index[node]: [(index[next], length) for next, length in targets.items()]
        for node, targets in graph.items()
    }
    # The last junction before the end must go to the end, or it is cut off.
    (last,) = (node for node, targets in graph.items() if end in targets)
    goal, finish = index[last], graph[last][end]

    def longest(node: int, visited: int) -> int:
        if node == goal:
            return finish
        best = -1
        for next, length in edges[node]:
            if not visited & next:
                rest = longest(next, visited | next)
                if rest >= 0:
                    best = max(best, rest + length)
        return best

    return longest(index[start], index[start])


def part_one(data: ParsedData):
    return longest_hike(data, slippery=True)


def part_two(data: ParsedData):
    return longest_hike(data, slippery=False)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
