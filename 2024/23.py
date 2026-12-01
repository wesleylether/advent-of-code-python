from collections import defaultdict

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = dict[str, set[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    network = defaultdict(set)
    for a, b in lines(data).map(lambda line: line.split("-")):
        network[a].add(b)
        network[b].add(a)

    return network


def triangles(network: ParsedData) -> set[frozenset[str]]:
    return {
        frozenset((a, b, c))
        for a, neighbors in network.items()
        for b in neighbors
        for c in neighbors & network[b]
    }


def cliques(network: ParsedData, clique: set, candidates: set, excluded: set):
    """Bron-Kerbosch: yields every maximal clique."""
    if not candidates and not excluded:
        yield clique
        return

    pivot = max(candidates | excluded, key=lambda node: len(network[node]))
    for node in list(candidates - network[pivot]):
        yield from cliques(
            network,
            clique | {node},
            candidates & network[node],
            excluded & network[node],
        )
        candidates = candidates - {node}
        excluded = excluded | {node}


def part_one(data: ParsedData):
    return List(triangles(data)).count_if(
        lambda triangle: List(triangle).any(lambda computer: computer.startswith("t"))
    )


def part_two(data: ParsedData):
    largest = List(cliques(data, set(), set(data), set())).max(key=len)
    return List(largest).sort().join(",")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
