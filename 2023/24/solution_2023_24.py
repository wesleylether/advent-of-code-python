from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from modules import List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Hailstone:
    position: tuple[int, int, int]
    velocity: tuple[int, int, int]


ParsedData = List[Hailstone]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda n: Hailstone(tuple(n[:3]), tuple(n[3:])))


def crossing(a: Hailstone, b: Hailstone) -> tuple[Fraction, Fraction] | None:
    """Where the paths of `a` and `b` cross in x/y, if both get there in the future."""
    (ax, ay, _), (avx, avy, _) = a.position, a.velocity
    (bx, by, _), (bvx, bvy, _) = b.position, b.velocity
    determinant = avx * bvy - avy * bvx
    if determinant == 0:
        return None
    ta = Fraction((bx - ax) * bvy - (by - ay) * bvx, determinant)
    tb = Fraction((bx - ax) * avy - (by - ay) * avx, determinant)
    if ta < 0 or tb < 0:
        return None
    return ax + ta * avx, ay + ta * avy


def cross(a, b) -> tuple:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def gauss(rows: list[list[Fraction]]) -> list[Fraction]:
    """Solves the linear system given as rows `[coefficients..., constant]`."""
    size = len(rows)
    for column in range(size):
        pivot = next(r for r in range(column, size) if rows[r][column] != 0)
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for r in range(size):
            if r != column and rows[r][column] != 0:
                factor = rows[r][column] / rows[column][column]
                rows[r] = [x - factor * y for x, y in zip(rows[r], rows[column])]
    return [rows[r][size] / rows[r][r] for r in range(size)]


def equations(a: Hailstone, b: Hailstone) -> list[list[Fraction]]:
    # The rock (P, V) hits every hailstone (p, v): (P - p) x (V - v) = 0. The
    # P x V term is the same for every hailstone, so the difference of two
    # hailstones is linear: P x (vb - va) + (pb - pa) x V = pb x vb - pa x va.
    wx, wy, wz = (b.velocity[i] - a.velocity[i] for i in range(3))
    dx, dy, dz = (b.position[i] - a.position[i] for i in range(3))
    constants = List(cross(b.position, b.velocity)).zip(cross(a.position, a.velocity))
    coefficients = [
        [0, wz, -wy, 0, -dz, dy],
        [-wz, 0, wx, dz, 0, -dx],
        [wy, -wx, 0, -dy, dx, 0],
    ]
    return [
        [Fraction(c) for c in row] + [Fraction(cb - ca)]
        for row, (cb, ca) in zip(coefficients, constants)
    ]


def part_one(data: ParsedData, low: int = 200000000000000, high: int = 400000000000000):
    crossings = List(combinations(data, 2)).map(lambda pair: crossing(*pair))
    return crossings.count_if(
        lambda point: point is not None and all(low <= c <= high for c in point)
    )


def part_two(data: ParsedData):
    first, second, third = data[:3]
    rock = gauss(equations(first, second) + equations(first, third))
    return int(sum(rock[:3]))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
