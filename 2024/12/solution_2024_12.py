from collections import deque

from modules import Direction, Grid, GridOrientation, List
from modules.advent_of_code import solve

ParsedData = Grid
Region = set[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def flood(grid: Grid, start) -> Region:
    region, queue = {start}, deque([start])
    while queue:
        for plant, neighbor in grid.neighbors(
            queue.popleft(), GridOrientation.Orthogonal
        ):
            if plant == grid[start] and neighbor not in region:
                region.add(neighbor)
                queue.append(neighbor)

    return region


def regions(grid: Grid) -> List[Region]:
    found, seen = List(), set()
    for _, position in grid:
        if position not in seen:
            region = flood(grid, position)
            seen |= region
            found.append(region)

    return found


def perimeter(region: Region) -> int:
    return (
        List(region)
        .map(
            lambda plot: List(Direction.orthogonal()).count_if(
                lambda d: d.move(plot) not in region
            )
        )
        .sum()
    )


def is_corner(region: Region, plot, direction: Direction) -> bool:
    side, other_side = direction.move(plot), direction.turn_right().move(plot)
    diagonal = direction.turn_right().move(side)
    outer = side not in region and other_side not in region
    inner = side in region and other_side in region and diagonal not in region
    return outer or inner


def sides(region: Region) -> int:
    """A polygon has as many sides as it has corners."""
    return (
        List(region)
        .cartesian(List(Direction.orthogonal()))
        .star_count_if(lambda plot, direction: is_corner(region, plot, direction))
    )


def part_one(data: ParsedData):
    return regions(data).map(lambda region: len(region) * perimeter(region)).sum()


def part_two(data: ParsedData):
    return regions(data).map(lambda region: len(region) * sides(region)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
