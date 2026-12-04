from modules import Grid, GridOrientation, GridValueType
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data, GridValueType.Int)


def part_one(data: ParsedData):
    return sum(
        height + 1
        for height, position in data
        if all(height < n for n in data.adjacent(position, GridOrientation.Orthogonal))
    )


def part_two(data: ParsedData):
    basins = data.regions(key=lambda height: height == 9).filter(
        lambda region: data[next(iter(region))] != 9
    )
    return basins.map(len).largest(3).product()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
