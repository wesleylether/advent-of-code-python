from math import sqrt
from typing import Iterable, TypeVar

from modules import List

T = TypeVar("T")


def integer_distribution(total, divisions) -> Iterable[tuple[int, ...]]:
    possible_numbers = range(1, total)

    def find_combinations(current, rest):
        if len(current) == divisions:
            if sum(current) == total:
                yield tuple(current)
            return
        for num in rest:
            yield from find_combinations(current + [num], rest)

    return sorted(
        find_combinations([], list(possible_numbers)), key=lambda x: (sum(x), tuple(x))
    )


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
    return sqrt(sum((c1 - c2) ** 2 for c1, c2 in zip(point1, point2)))
