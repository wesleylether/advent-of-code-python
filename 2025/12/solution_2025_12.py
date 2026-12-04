from dataclasses import dataclass
from functools import cache

from modules import List, blocks, ints, lines
from modules.advent_of_code import solve

Shape = frozenset[tuple[int, int]]


@dataclass(frozen=True)
class Region:
    width: int
    height: int
    presents: tuple[int, ...]


ParsedData = tuple[List[List[Shape]], List[Region]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    parts = blocks(data)
    shapes = List(parts[:-1]).map(lambda block: orientations(List(lines(block)[1:])))
    regions = (
        lines(parts[-1])
        .map(ints)
        .map(lambda numbers: Region(numbers[0], numbers[1], tuple(numbers[2:])))
    )
    return List(shapes), regions


def orientations(rows: List[str]) -> List[Shape]:
    """Every distinct rotation and mirror image of a shape, as sets of (x, y)."""
    grid = rows.map(list)
    return grid.orientations().map(to_cells).map(anchored).unique()


def to_cells(rows) -> Shape:
    return frozenset(
        (x, y)
        for y, row in enumerate(rows)
        for x, cell in enumerate(row)
        if cell == "#"
    )


def fits(shapes: List[List[Shape]], region: Region) -> bool:
    area = region.width * region.height
    cells = (
        List(region.presents)
        .enumerate_map(lambda index, count: count * len(shapes[index][0]))
        .sum()
    )

    if cells > area:
        return False
    if (region.width // 3) * (region.height // 3) >= sum(region.presents):
        return True
    return place(
        tuple(map(tuple, shapes)),
        region,
        region.presents,
        frozenset(),
        0,
        area - cells,
    )


def anchored(shape: Shape) -> Shape:
    """The shape moved so its first cell (in reading order) sits on (0, 0)."""
    ax, ay = min(shape, key=lambda cell: (cell[1], cell[0]))
    return frozenset((x - ax, y - ay) for x, y in shape)


@cache
def place(shapes, region: Region, counts, used, position: int, slack: int) -> bool:
    """Fill the grid cell by cell: cover the first free cell with a piece, or leave it empty."""
    if not any(counts):
        return True

    area = region.width * region.height
    while position < area and divmod(position, region.width)[::-1] in used:
        position += 1
    if position == area:
        return False
    used = frozenset(
        cell for cell in used if cell[1] * region.width + cell[0] > position
    )

    y, x = divmod(position, region.width)
    for index, count in enumerate(counts):
        if not count:
            continue
        rest = counts[:index] + (count - 1,) + counts[index + 1 :]
        for shape in shapes[index]:
            cells = {(x + dx, y + dy) for dx, dy in shape}
            inside = all(
                0 <= cx < region.width and 0 <= cy < region.height for cx, cy in cells
            )
            if inside and not cells & used:
                if place(shapes, region, rest, used | cells, position + 1, slack):
                    return True

    return slack > 0 and place(
        shapes, region, counts, used | {(x, y)}, position + 1, slack - 1
    )


def part_one(data: ParsedData):
    shapes, regions = data
    return regions.count_if(lambda region: fits(shapes, region))


# Answers
# ==========================================================================
solve(part_one, parse)
