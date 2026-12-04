from collections import Counter
from typing import Callable, Hashable, Iterable, TypeVar

T = TypeVar("T", bound=Hashable)


def life_step(
    alive: frozenset[T],
    neighbors: Callable[[T], Iterable[T]],
    born: Iterable[int] = (3,),
    survives: Iterable[int] = (2, 3),
) -> frozenset[T]:
    """One generation of a Game of Life on any set of cells.

    A dead cell becomes alive with a number of live neighbors in `born`, a live
    cell stays alive with a number in `survives`.
    """
    counts = Counter(n for cell in alive for n in neighbors(cell))
    return frozenset(
        cell
        for cell, count in counts.items()
        if count in (survives if cell in alive else born)
    )
