from modules import Grid, GridOrientation, GridValueType, dijkstra
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data, GridValueType.Int)


def enlarged(cave: Grid, times: int) -> Grid:
    big = Grid(cave.width * times, cave.height * times, 0)
    for x, y in big.positions():
        risk = (
            cave[x % cave.width, y % cave.height] + x // cave.width + y // cave.height
        )
        big[x, y] = (risk - 1) % 9 + 1
    return big


def lowest_risk(cave: Grid) -> int:
    return dijkstra(
        (0, 0),
        lambda position: [
            (neighbor, risk)
            for risk, neighbor in cave.neighbors(position, GridOrientation.Orthogonal)
        ],
        lambda position: position == (cave.width - 1, cave.height - 1),
    )


def part_one(data: ParsedData):
    return lowest_risk(data)


def part_two(data: ParsedData):
    return lowest_risk(enlarged(data, 5))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
