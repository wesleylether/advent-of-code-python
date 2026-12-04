import re

from modules import List, bfs, lines
from modules.advent_of_code import solve

# Every valve with its flow rate and the valves its tunnels lead to.
ParsedData = dict[str, tuple[int, List[str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def valve(line: str):
        name, *tunnels = re.findall(r"[A-Z]{2}", line)
        return name, (int(re.search(r"\d+", line)[0]), List(tunnels))

    return lines(data).map(valve).to_dict()


def best_per_opened(valves: ParsedData, minutes: int) -> dict[int, int]:
    """The most pressure released for every set (bitmask) of opened valves."""
    useful = List(valves).filter(lambda v: valves[v][0] > 0)
    distance = {
        start: dict(bfs(start, lambda v: valves[v][1])) for start in ["AA", *useful]
    }
    best: dict[int, int] = {}

    def visit(valve: str, time: int, opened: int, released: int):
        best[opened] = max(best.get(opened, 0), released)
        for bit, target in useful.enumerate():
            remaining = time - distance[valve][target] - 1
            if not opened & (1 << bit) and remaining > 0:
                visit(
                    target,
                    remaining,
                    opened | (1 << bit),
                    released + remaining * valves[target][0],
                )

    visit("AA", minutes, 0, 0)
    return best


def part_one(data: ParsedData):
    return max(best_per_opened(data, 30).values())


def part_two(data: ParsedData):
    # You and the elephant open disjoint sets of valves. First let every set
    # know the best of all its subsets, then split the valves in two.
    best = best_per_opened(data, 26)
    size = 1 << sum(flow > 0 for flow, _ in data.values())
    within = [best.get(mask, 0) for mask in range(size)]
    for bit in range(size.bit_length() - 1):
        for mask in range(size):
            if mask & (1 << bit):
                within[mask] = max(within[mask], within[mask ^ (1 << bit)])
    return max(within[mask] + within[(size - 1) ^ mask] for mask in range(size))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
