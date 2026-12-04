import re
from math import isqrt

from modules import List, blocks, lines
from modules.advent_of_code import solve

Vector = tuple[int, int, int]
# The open tiles and walls of the map, and the path as numbers and turns.
ParsedData = tuple[dict[tuple[int, int], str], List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    board, path = blocks(data)
    rows = lines(board)
    # The input loader strips the indent of the first row; it equals the second's.
    rows[0] = rows[1][: len(rows[1]) - len(rows[1].lstrip())] + rows[0].lstrip()
    tiles = {
        (x, y): cell
        for y, row in rows.enumerate()
        for x, cell in enumerate(row)
        if cell in ".#"
    }
    return tiles, List(re.findall(r"\d+|[LR]", path))


def password(x: int, y: int, facing: int) -> int:
    return 1000 * (y + 1) + 4 * (x + 1) + facing


def part_one(data: ParsedData):
    tiles, path = data
    steps = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    x, y = min(p for p in tiles if p[1] == 0)
    facing = 0
    for instruction in path:
        if instruction in "LR":
            facing = (facing + (1 if instruction == "R" else -1)) % 4
            continue
        dx, dy = steps[facing]
        for _ in range(int(instruction)):
            target = (x + dx, y + dy)
            if target not in tiles:
                # Wrap around: walk back to the other side of the board.
                target = (x, y)
                while (target[0] - dx, target[1] - dy) in tiles:
                    target = (target[0] - dx, target[1] - dy)
            if tiles[target] == "#":
                break
            x, y = target

    return password(x, y, facing)


def add(*vectors: Vector) -> Vector:
    return tuple(map(sum, zip(*vectors)))


def scale(vector: Vector, factor: int) -> Vector:
    return tuple(v * factor for v in vector)


def cross(a: Vector, b: Vector) -> Vector:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def fold(tiles: dict) -> dict[Vector, tuple[tuple[int, int], Vector, Vector]]:
    """Fold the net into a cube [0, 2 * size]^3 (doubled, so tile centres are odd).

    Returns every tile centre with its map position and the 3D directions of
    right, down and outwards on its face.
    """
    size = isqrt(len(tiles) // 6)
    faces = {(x // size, y // size) for x, y in tiles}
    first = min(faces, key=lambda f: (f[1], f[0]))
    # Per face: corner, right, down and outward normal.
    placed = {first: ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, -1))}
    queue = [first]
    while queue:
        face = queue.pop()
        corner, right, down, normal = placed[face]
        minus_normal = scale(normal, -1)
        neighbors = {
            (1, 0): (add(corner, scale(right, 2 * size)), minus_normal, down, right),
            (-1, 0): (
                add(corner, scale(normal, -2 * size)),
                normal,
                down,
                scale(right, -1),
            ),
            (0, 1): (add(corner, scale(down, 2 * size)), right, minus_normal, down),
            (0, -1): (
                add(corner, scale(normal, -2 * size)),
                right,
                normal,
                scale(down, -1),
            ),
        }
        for (dx, dy), orientation in neighbors.items():
            neighbor = (face[0] + dx, face[1] + dy)
            if neighbor in faces and neighbor not in placed:
                placed[neighbor] = orientation
                queue.append(neighbor)

    cube = {}
    for x, y in tiles:
        corner, right, down, normal = placed[x // size, y // size]
        centre = add(
            corner, scale(right, 2 * (x % size) + 1), scale(down, 2 * (y % size) + 1)
        )
        cube[centre] = (x, y), right, down, normal
    return cube


def part_two(data: ParsedData):
    tiles, path = data
    cube = fold(tiles)
    size = isqrt(len(tiles) // 6)
    start = min(p for p in tiles if p[1] == 0)
    position = next(c for c, (tile, *_) in cube.items() if tile == start)
    _, direction, _, normal = cube[position]
    for instruction in path:
        if instruction == "R":
            direction = cross(direction, normal)
        elif instruction == "L":
            direction = cross(normal, direction)
        else:
            for _ in range(int(instruction)):
                target, new_direction, new_normal = (
                    add(position, scale(direction, 2)),
                    direction,
                    normal,
                )
                if any(d and not 0 < v < 2 * size for v, d in zip(target, direction)):
                    # Over the edge: down the next face, which faces the old direction.
                    target = add(position, direction, scale(normal, -1))
                    new_direction, new_normal = scale(normal, -1), direction
                if tiles[cube[target][0]] == "#":
                    break
                position, direction, normal = target, new_direction, new_normal

    (x, y), right, down, _ = cube[position]
    facing = [right, down, scale(right, -1), scale(down, -1)].index(direction)
    return password(x, y, facing)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
