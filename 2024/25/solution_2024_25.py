import operator

from modules import Grid, List, blocks
from modules.advent_of_code import solve

ParsedData = tuple[List[List[int]], List[List[int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    grids = blocks(data).map(Grid.from_string)
    heights = lambda grid: grid.columns().map(lambda column: column.count("#") - 1)
    is_lock = lambda grid: grid[0, 0] == "#"
    return grids.filter(is_lock).map(heights), grids.filter(
        lambda g: not is_lock(g)
    ).map(heights)


def fits(lock: List[int], key: List[int]) -> bool:
    return lock.zip(key).star_map(operator.add).all(lambda height: height <= 5)


def part_one(data: ParsedData):
    locks, keys = data
    return locks.cartesian(keys).star_count_if(fits)


# Answers
# ==========================================================================
solve(part_one, parse)
