from modules import List, bfs, ints, lines
from modules.advent_of_code import solve

ParsedData = dict[int, List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda ids: (ids[0], ids[1:])).to_dict()


def group(pipes: ParsedData, program: int) -> frozenset[int]:
    return frozenset(state for state, _ in bfs(program, pipes.get))


def part_one(data: ParsedData):
    return len(group(data, 0))


def part_two(data: ParsedData):
    return List(data).map(lambda program: group(data, program)).unique().length()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
