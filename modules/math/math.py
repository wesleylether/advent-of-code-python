from math import sqrt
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
