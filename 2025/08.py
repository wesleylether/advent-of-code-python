import re

from modules.advent_of_code import solve
from modules.data_structures.list import List
from modules.math.math import combine, distance

ParsedData = List[tuple[int, ...]]


def parse(data, _=None) -> ParsedData:
    return List(
        tuple(int(x) for x in re.findall(r"(-?\d+)", line))
        for line in data.splitlines()
    )


def connect(data: ParsedData, max_connections):
    circuit_map = {point: point for point in data}

    def find_root(point):
        if circuit_map[point] == point:
            return point

        circuit_map[point] = find_root(circuit_map[point])
        return circuit_map[point]

    # Pre-sort all pairs by Euclidean distance (Kruskal-style)
    closest = List(combine(data, 2)).sort(key=lambda pair: distance(pair[0], pair[1]))

    unique_circuits_count = len(data)

    index = 0
    while index < max_connections and unique_circuits_count > 1:
        p1, p2 = closest[index]

        root_p1 = find_root(p1)
        root_p2 = find_root(p2)

        if root_p1 != root_p2:
            # Union by attaching the root of one tree to the other (path compression in find_root handles the rest)
            circuit_map[root_p2] = root_p1
            unique_circuits_count -= 1

        if unique_circuits_count == 1:
            break

        index += 1

    final_circuits = {}
    for point in data:
        root = find_root(point)
        if root not in final_circuits:
            final_circuits[root] = List()
        final_circuits[root].append(point)

    return final_circuits.values(), closest[index]


def part_one(data: ParsedData, max_connections):
    circuits, _ = connect(data, max_connections)
    sizes = List(circuits).map(lambda x: len(x)).sort(reverse=True)

    return sizes[:3].product()


def part_two(data: ParsedData):
    n = len(data)
    max_pairs = n * (n - 1) // 2
    _, last = connect(data, max_pairs)
    p1, p2 = last
    return p1[0] * p2[0]


# Answers
# ==========================================================================
solve(part_one, parse, 1000)
solve(part_two, parse)
