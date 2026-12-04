from modules import Grid, manhattan
from modules.advent_of_code import solve

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def distances(image: Grid, factor: int) -> int:
    empty_columns = [
        x for x, column in image.columns().enumerate() if "#" not in column
    ]
    empty_rows = [y for y, row in image.rows().enumerate() if "#" not in row]

    def expand(galaxy: tuple[int, int]) -> tuple[int, int]:
        x, y = galaxy
        wider = sum(c < x for c in empty_columns) * (factor - 1)
        taller = sum(r < y for r in empty_rows) * (factor - 1)
        return x + wider, y + taller

    galaxies = image.find_all("#").map(expand)
    return galaxies.combinations(2).star_map(manhattan).sum()


def part_one(data: ParsedData):
    return distances(data, 2)


def part_two(data: ParsedData, factor=1_000_000):
    return distances(data, factor)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
