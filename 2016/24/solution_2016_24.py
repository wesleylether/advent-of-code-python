from modules import Grid, GridOrientation, List, bfs
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def distances(grid: Grid) -> dict[tuple[str, str], int]:
    def neighbors(position):
        return (
            List(grid.neighbors(position, GridOrientation.Orthogonal))
            .filter(lambda neighbor: neighbor[0] != "#")
            .map(lambda neighbor: neighbor[1])
        )

    return {
        (grid[start], grid[position]): distance
        for start in grid.positions()
        if grid[start].isdigit()
        for position, distance in bfs(start, neighbors)
        if grid[position].isdigit()
    }


def shortest_route(grid: Grid, back_home: bool) -> int:
    distance = distances(grid)
    return (
        List(grid.values())
        .filter(lambda cell: cell.isdigit() and cell != "0")
        .permutations(None)
        .map(lambda route: List(["0", *route, *(["0"] if back_home else [])]))
        .map(lambda route: route.pairs().map(distance.get).sum())
        .min()
    )


def part_one(data: ParsedData):
    return shortest_route(data, back_home=False)


def part_two(data: ParsedData):
    return shortest_route(data, back_home=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
