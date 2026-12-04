from math import isqrt

from modules import List, blocks, lines
from modules.advent_of_code import solve

Tile = tuple[str, ...]
ParsedData = dict[int, Tile]

MONSTER = ["                  # ", "#    ##    ##    ###", " #  #  #  #  #  #   "]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return {
        int(lines(block)[0][5:-1]): tuple(lines(block)[1:]) for block in blocks(data)
    }


def orientations(tile: Tile) -> List[Tile]:
    return List(tile).orientations().map(lambda rows: tuple(map("".join, rows)))


def top(tile: Tile) -> str:
    return tile[0]


def bottom(tile: Tile) -> str:
    return tile[-1]


def left(tile: Tile) -> str:
    return "".join(row[0] for row in tile)


def right(tile: Tile) -> str:
    return "".join(row[-1] for row in tile)


def edge_counts(tiles: ParsedData) -> dict[str, int]:
    """How many tiles have each edge (an edge and its reverse count as one)."""
    edges = List(tiles.values()).map(
        lambda tile: List([top, bottom, left, right]).map(lambda side: side(tile))
    )
    return edges.chain().map(lambda edge: min(edge, edge[::-1])).counts()


def is_outer(counts: dict[str, int], edge: str) -> bool:
    return counts[min(edge, edge[::-1])] == 1


def corners(tiles: ParsedData) -> List[int]:
    counts = edge_counts(tiles)
    return List(tiles).filter(
        lambda tile_id: List([top, bottom, left, right]).count_if(
            lambda side: is_outer(counts, side(tiles[tile_id]))
        )
        == 2
    )


def assemble(tiles: ParsedData) -> List[str]:
    """The image: all tiles in place, without their borders."""
    counts, size = edge_counts(tiles), isqrt(len(tiles))
    corner = corners(tiles).first()
    placed = {
        (0, 0): orientations(tiles[corner]).find(
            lambda t: is_outer(counts, top(t)) and is_outer(counts, left(t))
        )
    }
    remaining = set(tiles) - {corner}
    for row in range(size):
        for column in range(size):
            if (row, column) in placed:
                continue
            above, before = placed.get((row - 1, column)), placed.get((row, column - 1))
            tile_id, tile = next(
                (tile_id, tile)
                for tile_id in remaining
                for tile in orientations(tiles[tile_id])
                if (above is None or top(tile) == bottom(above))
                and (before is None or left(tile) == right(before))
            )
            placed[row, column] = tile
            remaining.remove(tile_id)

    return List(
        "".join(placed[row, column][y][1:-1] for column in range(size))
        for row in range(size)
        for y in range(1, len(tiles[corner]) - 1)
    )


def monsters(image: Tile) -> int:
    parts = [
        (dx, dy)
        for dy, line in enumerate(MONSTER)
        for dx, c in enumerate(line)
        if c == "#"
    ]
    return sum(
        all(image[y + dy][x + dx] == "#" for dx, dy in parts)
        for y in range(len(image) - len(MONSTER) + 1)
        for x in range(len(image[0]) - len(MONSTER[0]) + 1)
    )


def part_one(data: ParsedData):
    return corners(data).product()


def part_two(data: ParsedData):
    image = assemble(data)
    found = orientations(tuple(image)).map(monsters).max()
    return image.join().count("#") - found * "".join(MONSTER).count("#")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
