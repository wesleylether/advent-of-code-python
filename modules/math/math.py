from fractions import Fraction
from math import inf, sqrt
from typing import Iterable, TypeVar

from modules.data_structures.list import List

T = TypeVar("T")


def integer_distribution(total, divisions) -> Iterable[tuple[int, ...]]:
    """All ways to write `total` as `divisions` positive integers, in lexicographic order."""
    if divisions == 1:
        if total >= 1:
            yield (total,)
        return

    for first in range(1, total - divisions + 2):
        for rest in integer_distribution(total - first, divisions - 1):
            yield first, *rest


def combine(array: list[T], k: int | None = None) -> Iterable[List[T]]:
    n = len(array)

    if k is None:
        for kk in range(1, n + 1):
            yield from combine(array, kk)
        return

    if k > n or k <= 0:
        return

    if k == 1:
        for i in range(n):
            # Ensure that a single element stays atomic (e.g., a tuple does not get expanded)
            yield List([array[i]])
        return

    for i in range(0, n - k + 1):
        head = array[i : i + 1]
        for subset in combine(array[i + 1 :], k - 1):
            yield List(head) + subset


def distance(point1: tuple[int, ...], point2: tuple[int, ...]) -> float:
    """Euclidean distance between two points."""
    return sqrt(sum((c1 - c2) ** 2 for c1, c2 in zip(point1, point2)))


def manhattan(point1: tuple[int, ...], point2: tuple[int, ...]) -> int:
    """Manhattan (taxicab) distance between two points."""
    return sum(abs(c1 - c2) for c1, c2 in zip(point1, point2))


def merge_ranges(ranges: Iterable[tuple[int, int]]) -> List[tuple[int, int]]:
    """Merge inclusive `(start, end)` ranges that overlap or touch, sorted by start."""
    merged: List[tuple[int, int]] = List()
    for start, end in sorted(ranges):
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))

    return merged


def solve_linear(
    equations: Iterable[tuple[dict, tuple]],
) -> dict:
    """Solve a sparse system of linear equations and return every variable it pins down.

    Each equation is `({variable: coefficient, ...}, constant)`, where the constant is a
    tuple so several right-hand sides share one elimination (x and y of a position):
    `({"A": 2, "B": -1, "C": -1}, (0, 0))` says A lies halfway between B and C.
    Variables that stay free (the system can be underdetermined) are left out.
    Values are `Fraction`s.
    """
    rows: dict = {}  # pivot variable -> (coefficients, constant), kept in reduced form

    def subtract(row, other, factor):
        coefficients = dict(row[0])
        for variable, value in other[0].items():
            coefficients[variable] = coefficients.get(variable, 0) - factor * value
            if coefficients[variable] == 0:
                del coefficients[variable]
        constant = tuple(a - factor * b for a, b in zip(row[1], other[1]))
        return coefficients, constant

    for coefficients, constant in equations:
        row = (
            {v: Fraction(c) for v, c in coefficients.items() if c},
            tuple(map(Fraction, constant)),
        )
        for pivot in [v for v in row[0] if v in rows]:
            row = subtract(row, rows[pivot], row[0][pivot])
        if not row[0]:
            continue
        pivot, scale = next(iter(row[0].items()))
        row = (
            {v: c / scale for v, c in row[0].items()},
            tuple(c / scale for c in row[1]),
        )
        for other, other_row in rows.items():
            if pivot in other_row[0]:
                rows[other] = subtract(other_row, row, other_row[0][pivot])
        rows[pivot] = row

    return {v: constant for v, (cs, constant) in rows.items() if len(cs) == 1}


def min_cost_assignment(costs: list[list[int]]) -> int:
    """Lowest total cost to give every row its own column (Hungarian algorithm).

    `costs[row][column]`, with at most as many rows as columns. `math.inf` marks a pair
    that is not allowed. Runs in O(rows² · columns), so hundreds of rows are fine.
    """
    rows, columns = len(costs), len(costs[0]) if costs else 0
    row_potential, column_potential = [0] * (rows + 1), [0] * (columns + 1)
    owner = [0] * (columns + 1)  # owner[c]: 1-based row on column c, 0 = free
    for row in range(1, rows + 1):
        owner[0], column = row, 0
        slack, previous = [inf] * (columns + 1), [0] * (columns + 1)
        used = [False] * (columns + 1)
        while owner[column]:
            used[column], current = True, owner[column]
            delta, next_column = inf, 0
            for c in range(1, columns + 1):
                if used[c]:
                    continue
                reduced = (
                    costs[current - 1][c - 1]
                    - row_potential[current]
                    - column_potential[c]
                )
                if reduced < slack[c]:
                    slack[c], previous[c] = reduced, column
                if slack[c] < delta:
                    delta, next_column = slack[c], c
            if delta == inf:
                raise ValueError("No complete assignment exists")
            for c in range(columns + 1):
                if used[c]:
                    row_potential[owner[c]] += delta
                    column_potential[c] -= delta
                else:
                    slack[c] -= delta
            column = next_column
        while column:
            owner[column] = owner[previous[column]]
            column = previous[column]

    return sum(costs[owner[c] - 1][c - 1] for c in range(1, columns + 1) if owner[c])
