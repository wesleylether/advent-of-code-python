from modules import Grid, List
from modules.advent_of_code import solve

ParsedData = tuple[Grid, dict[str, List[tuple[int, int]]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    grid = Grid.from_string(data)
    antennas = List(grid).star_filter(lambda frequency, _: frequency != ".")
    return grid, {
        frequency: positions.map(lambda antenna: antenna[1])
        for frequency, positions in antennas.group_by(lambda a: a[0]).items()
    }


def antinodes(grid: Grid, antennas, harmonics: range) -> set[tuple[int, int]]:
    nodes = set()
    for positions in antennas.values():
        for (ax, ay), (bx, by) in positions.permutations(2):
            dx, dy = ax - bx, ay - by
            for step in harmonics:
                node = ax + dx * step, ay + dy * step
                if node not in grid:
                    break
                nodes.add(node)

    return nodes


def part_one(data: ParsedData):
    grid, antennas = data
    return len(antinodes(grid, antennas, range(1, 2)))


def part_two(data: ParsedData):
    grid, antennas = data
    return len(antinodes(grid, antennas, range(max(grid.width, grid.height))))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
