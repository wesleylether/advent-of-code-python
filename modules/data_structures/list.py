import operator
from collections import Counter, UserList
from copy import deepcopy
from functools import reduce
from itertools import (
    accumulate,
    chain,
    combinations,
    groupby,
    permutations,
    product,
    starmap,
)
from math import prod
from statistics import median
from typing import Callable, Generic, Iterator, TypeVar

from modules.enums import Flip, Rotation

T = TypeVar("T")
U = TypeVar("U")


class List(Generic[T], UserList[T]):
    _SENTINEL = object()

    def enumerate(self) -> Iterator[T]:
        return enumerate(self)

    def filter(self, func) -> "List[T]":
        return List(filter(func, self))

    def sort(self, *args, **kwargs) -> "List[T]":
        return List(sorted(self, *args, **kwargs))

    def iter(self) -> Iterator[T]:
        return iter(self)

    def length(self) -> int:
        return len(self)

    def star_filter(self, func) -> "List[T]":
        return List(item for item in self if func(*item))

    def map(self, func: Callable[[T], U]) -> "List[U]":
        return List(map(func, self))

    def enumerate_map(self, func: Callable[[int, T], U]) -> "List[U]":
        """Map `func(index, item)` over the list."""
        return List(starmap(func, enumerate(self)))

    def star_map(self, func: Callable[..., U]) -> "List[U]":
        return List(starmap(func, self))

    def map_each(self, func) -> "List[List[T]]":
        return self.map(lambda i: List(map(func, i)))

    def star_map_each(self, func) -> "List[List[T]]":
        return self.map(lambda i: List(starmap(func, i)))

    def reduce(self, func, initial=_SENTINEL):
        if initial is self._SENTINEL:
            return reduce(func, self)

        return reduce(func, self, initial)

    def swap_items(self, i: int, j: int) -> "List[T]":
        self[i], self[j] = self[j], self[i]
        return self

    def find(self, func, default=None) -> T:
        """First item for which `func(item)` is truthy, else `default`."""
        return next(filter(func, self), default)

    def first_repeat(self, default=None) -> T:
        """First item that already appeared earlier in the list, else `default`."""
        seen = set()
        return next((item for item in self if item in seen or seen.add(item)), default)

    def first(self, default=None) -> T:
        return self[0] if self else default

    def last(self, default=None) -> T:
        return self[-1] if self else default

    def any(self, func=bool) -> bool:
        return any(map(func, self))

    def all(self, func=bool) -> bool:
        return all(map(func, self))

    def none(self, func=bool) -> bool:
        return not any(map(func, self))

    def count_if(self, func=bool) -> int:
        """Number of items for which `func(item)` is truthy."""
        return sum(1 for item in self if func(item))

    def star_count_if(self, func) -> int:
        """Number of items for which `func(*item)` is truthy."""
        return sum(1 for item in self if func(*item))

    def zip(self, *others) -> "List[tuple]":
        return List(zip(self, *others))

    def pairs(self) -> "List[tuple[T, T]]":
        """Consecutive pairs: [a, b, c] -> [(a, b), (b, c)]."""
        return List(zip(self, self[1:]))

    def diffs(self) -> "List[T]":
        """Consecutive differences: [a, b, c] -> [b - a, c - b]."""
        return self.pairs().star_map(lambda a, b: b - a)

    def cyclic_distance(self, a: T, b: T, full_lap: bool = True) -> int:
        """Steps forward from `a` to `b` when the list repeats endlessly.

        `a == b` is a full lap (`len`), or 0 with `full_lap=False`.
        """
        distance = (self.index(b) - self.index(a)) % len(self)
        return distance or (len(self) if full_lap else 0)

    def cyclic_steps(self, targets, start=None, full_lap: bool = True) -> "List[int]":
        """Cyclic distance per step from `start` (default: first item) via `targets`."""
        path = List([self.first() if start is None else start, *targets])
        return path.pairs().star_map(lambda a, b: self.cyclic_distance(a, b, full_lap))

    def cyclic_greedy_order(self, targets, start=None) -> "List[T]":
        """Order `targets` so every step from `start` (default: first item) is the
        longest cyclic distance left; this maximises `cyclic_steps(...).sum()`."""
        remaining = List(targets).counts()
        position = self.first() if start is None else start
        order = List()
        while +remaining:
            position = max(+remaining, key=lambda c: self.cyclic_distance(position, c))
            remaining[position] -= 1
            order.append(position)
        return order

    def cartesian(self, *others, repeat: int = 1) -> "List[tuple]":
        """Cartesian product (itertools.product) of this list with others."""
        return List(product(self, *others, repeat=repeat))

    def group_by(self, func) -> dict:
        groups: dict = {}
        for item in self:
            groups.setdefault(func(item), List()).append(item)
        return groups

    def join(self, separator: str = "") -> str:
        return separator.join(map(str, self))

    def to_set(self) -> set:
        return set(self)

    def to_dict(self) -> dict:
        return dict(self)

    def window(self, size: int) -> "List[List[T]]":
        return List([self[i : i + size] for i in range(len(self) - size + 1)])

    def group_runs(self, key=None) -> "List[List[T]]":
        """Group consecutive items with the same key: [1, 1, 2, 1] -> [[1, 1], [2], [1]]."""
        return List(List(group) for _, group in groupby(self, key))

    def chunk(self, size: int) -> "List[List[T]]":
        return List([self[i : i + size] for i in range(0, len(self), size)])

    def unique(self) -> "List[T]":
        return List(set(self))

    def accumulate(self, func=operator.add, initial=_SENTINEL) -> "List[T]":
        if initial is self._SENTINEL:
            return List(accumulate(self, func))

        return List(accumulate(self, func, initial=initial))

    def sum(self, initial=_SENTINEL) -> int:
        if initial is self._SENTINEL:
            return sum(self)

        return sum(self, initial)  # type: ignore

    def product(self, initial=_SENTINEL) -> int:
        if initial is self._SENTINEL:
            return prod(self)

        return prod(self, start=initial)  # type: ignore

    def largest(self, n: int, key=None) -> "List[T]":
        """The `n` largest items, largest first."""
        return self.sort(key=key, reverse=True)[:n]

    def smallest(self, n: int, key=None) -> "List[T]":
        """The `n` smallest items, smallest first."""
        return self.sort(key=key)[:n]

    def counts(self) -> Counter:
        return Counter(self)

    def most_common(self, n: int | None = None) -> "List[T]":
        """Values ordered from most to least frequent (ties keep first-seen order)."""
        return List(value for value, _ in self.counts().most_common(n))

    def least_common(self, n: int | None = None) -> "List[T]":
        """Values ordered from least to most frequent (ties keep first-seen order)."""
        ordered = sorted(self.counts().items(), key=lambda item: item[1])
        return List(value for value, _ in ordered[:n])

    def min(self, key=None, default=_SENTINEL):
        if default is self._SENTINEL:
            return min(self, key=key)

        return min(self, key=key, default=default)

    def max(self, key=None, default=_SENTINEL):
        if default is self._SENTINEL:
            return max(self, key=key)

        return max(self, key=key, default=default)

    def mean(self):
        return self.sum() / len(self)

    def median(self):
        return median(self)

    def flatten(self) -> "List[T]":
        """Flatten nested (List or list) items into one List."""

        def walk(items):
            for item in items:
                if isinstance(item, (UserList, list)):
                    yield from walk(item)
                else:
                    yield item

        return List(walk(self))

    def chain(self) -> "List":
        """Flatten exactly one level: [[1, 2], [3]] -> [1, 2, 3]."""
        return List(chain.from_iterable(self))

    def flip(self, flip: Flip = Flip.Horizontal) -> "List[T]":
        match flip:
            case Flip.Horizontal:
                return List(l[::-1] for l in self)
            case Flip.Vertical:
                return List(self[::-1])

    def deepcopy(self) -> "List[T]":
        return List(deepcopy(self.data))

    def transpose(self) -> "List[T]":
        return List(zip(*self)).map(List)

    def reverse(self) -> "List[T]":
        return List(reversed(self))

    def permutations(self, r: int) -> "List[List[T]]":
        return List([List(i) for i in permutations(self, r)])

    def combinations(self, r: int) -> "List[List[T]]":
        return List([List(i) for i in combinations(self, r)])

    def orientations(self) -> "List[List]":
        """All eight rotations and mirror images of a 2D list (a list of rows)."""
        rotations = List([self, *(self.rotate(rotation) for rotation in Rotation)])
        return rotations + rotations.map(lambda rows: List(rows).flip())

    def rotate(self, rotation: Rotation = Rotation.R90) -> "List[T]":
        def rotate_list(l: List[T]) -> List[T]:
            n = len(l)
            m = len(l[0])

            new_height = m
            new_width = n

            rotated = [[0] * new_width for _ in range(new_height)]

            for r in range(n):
                for c in range(m):
                    rotated[c][new_height - 1 - r] = l[r][c]

            return List(rotated)

        match rotation:
            case Rotation.R90:
                return rotate_list(self)
            case Rotation.R180:
                return rotate_list(rotate_list(self))
            case Rotation.R270:
                return rotate_list(rotate_list(rotate_list(self)))
