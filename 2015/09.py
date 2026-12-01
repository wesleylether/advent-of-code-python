import re
from collections import defaultdict

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = dict[str, dict[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    distances = defaultdict(dict)
    for start, end, distance in lines(data).map(
        lambda line: re.match(r"(\w+) to (\w+) = (\d+)", line).groups()
    ):
        distances[start][end] = distances[end][start] = int(distance)

    return distances


def route_lengths(distances: ParsedData) -> List[int]:
    cities = List(distances)
    return cities.permutations(len(cities)).map(
        lambda route: route.pairs().star_map(lambda a, b: distances[a][b]).sum()
    )


def part_one(data: ParsedData):
    return route_lengths(data).min()


def part_two(data: ParsedData):
    return route_lengths(data).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
