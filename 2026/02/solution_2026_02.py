from modules import List, lines
from modules.advent_of_code import solve

WAYPOINTS = List('roygbv')

ParsedData = List[str]


# Start coding here
# ==========================================================================◊
def parse(data) -> ParsedData:
    return List(data)


def part_one(data: ParsedData):
    return WAYPOINTS.cyclic_steps(data).sum()


def part_two(data: ParsedData):
    return WAYPOINTS.cyclic_steps(WAYPOINTS.cyclic_greedy_order(data)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
