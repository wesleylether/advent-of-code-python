from collections import defaultdict, deque

from modules import lines
from modules.advent_of_code import solve

ParsedData = dict[str, set[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    graph = defaultdict(set)
    for line in lines(data):
        name, others = line.split(": ")
        for other in others.split():
            graph[name].add(other)
            graph[other].add(name)
    return dict(graph)


def cut_side(graph: ParsedData, source: str, sink: str, cuts: int) -> set[str] | None:
    """The source side when exactly `cuts` wires separate `source` from `sink`.

    Finds edge-disjoint paths (unit max flow); after `cuts` of them, the components
    are apart exactly when the sink can no longer be reached.
    """
    flow = defaultdict(int)
    for _ in range(cuts + 1):
        parents, queue = {source: None}, deque([source])
        while queue and sink not in parents:
            node = queue.popleft()
            for next in graph[node]:
                if next not in parents and flow[node, next] < 1:
                    parents[next] = node
                    queue.append(next)
        if sink not in parents:
            return set(parents)
        node = sink
        while parents[node] is not None:
            flow[parents[node], node] += 1
            flow[node, parents[node]] -= 1
            node = parents[node]
    return None


def part_one(data: ParsedData):
    source, *others = data
    sides = (cut_side(data, source, sink, 3) for sink in others)
    side = next(side for side in sides if side is not None)
    return len(side) * (len(data) - len(side))


# Answers
# ==========================================================================
solve(part_one, parse)
