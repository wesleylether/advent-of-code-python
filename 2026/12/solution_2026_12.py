import re
from dataclasses import dataclass

from modules import (
    Direction,
    Grid,
    GridOrientation,
    List,
    bfs,
    blocks,
    dijkstra_distances,
)
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Room:
    layout: List[str]  # recursive mode: the names of the rooms inside it
    walls: Grid  # mundane mode: walls (#) and empty space (.)


ParsedData = dict[str, Room]

Port = tuple[
    Direction, int
]  # an opening on a side of a block, by its offset along that side
Summary = dict[Port, dict[Port, int]]  # fewest steps between the openings of a block


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return {
        re.search(r'"(.)"', title)[1]: Room(
            List(layout.split()), Grid.from_string(walls)
        )
        for title, layout, walls in blocks(data).map(str.strip).chunk(3)
    }


def side_cell(side: Direction, offset: int, size: int) -> tuple[int, int]:
    """The (x, y) of the cell `offset` along `side` of a square of `size`."""
    return {
        Direction.Up: (offset, 0),
        Direction.Right: (size - 1, offset),
        Direction.Down: (offset, size - 1),
        Direction.Left: (0, offset),
    }[side]


def mundane(walls: Grid) -> Summary:
    """Steps between the openings of one room deployed in mundane mode."""
    ports = {
        side_cell(side, offset, walls.width): (side, offset)
        for side in Direction.orthogonal()
        for offset in range(walls.width)
        if walls[side_cell(side, offset, walls.width)] == "."
    }

    def steps(cell) -> dict[Port, int]:
        reach = bfs(
            cell,
            lambda pos: [
                p
                for value, p in walls.neighbors(pos, GridOrientation.Orthogonal)
                if value == "."
            ],
        )
        return {ports[p]: d for p, d in reach if p in ports and p != cell}

    summary = {port: steps(cell) for cell, port in ports.items()}
    return {port: targets for port, targets in summary.items() if targets}


def combine(layout: List[str], inner: dict[str, Summary], size: int) -> Summary:
    """Steps between the openings of a block of rooms placed as in `layout`.

    Every room in it is a block of `size` cells wide, known only by its openings. Only
    openings that lead to another opening are kept, which keeps the summaries tiny
    however deep the recursion goes.
    """

    def neighbors(node):
        x, y, port = node
        yield from (((x, y, q), d) for q, d in inner[layout[y][x]][port].items())
        side, offset = port
        nx, ny = side.move((x, y))
        if (side.opposite(), offset) in inner.get(outer(nx, ny), {}):
            yield (nx, ny, (side.opposite(), offset)), 1

    def outer(x, y) -> str | None:
        return layout[y][x] if 0 <= x < len(layout) and 0 <= y < len(layout) else None

    def boundary(node) -> Port | None:
        x, y, (side, offset) = node
        if outer(*side.move((x, y))) is not None:
            return None
        along = x if side in (Direction.Up, Direction.Down) else y
        return side, along * size + offset

    starts = [
        (x, y, port)
        for y, row in enumerate(layout)
        for x, name in enumerate(row)
        for port in inner[name]
        if boundary((x, y, port))
    ]
    summary = {
        boundary(start): {
            boundary(node): d
            for node, d in dijkstra_distances(start, neighbors).items()
            if boundary(node) and node != start
        }
        for start in starts
    }
    return {port: targets for port, targets in summary.items() if targets}


def workshop(data: ParsedData, expansions: int) -> Summary:
    """The summary of room T after `expansions` recursive expansions."""
    size = data["T"].walls.width
    width = len(data["T"].layout)
    return (
        List(range(expansions + 1)).reduce(
            lambda inner, level: {
                name: combine(room.layout, inner, size * width**level)
                for name, room in data.items()
            },
            {name: mundane(room.walls) for name, room in data.items()},
        )
    )["T"]


def part_one(data: ParsedData, expansions: int):
    return min(
        d
        for (side, _), targets in workshop(data, expansions).items()
        if side == Direction.Left
        for (target, _), d in targets.items()
        if target == Direction.Right
    )


# Answers
# ==========================================================================
solve(part_one, parse, 8)
