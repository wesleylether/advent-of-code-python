from modules import Direction, List
from modules.advent_of_code import solve

ParsedData = List[Direction]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip()).map(Direction.from_arrow)


def visited_houses(moves: ParsedData) -> set[tuple[int, int]]:
    return moves.accumulate(lambda house, move: move.move(house), (0, 0)).to_set()


def part_one(data: ParsedData):
    return len(visited_houses(data))


def part_two(data: ParsedData):
    return len(visited_houses(data[::2]) | visited_houses(data[1::2]))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
