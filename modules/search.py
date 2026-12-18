from collections import deque
from heapq import heappop, heappush
from itertools import count
from typing import Callable, Hashable, Iterable, Iterator, TypeVar

T = TypeVar("T", bound=Hashable)


def bfs(start: T, neighbors: Callable[[T], Iterable[T]]) -> Iterator[tuple[T, int]]:
    """Breadth-first search: yields `(state, distance)` in order of distance.

    `neighbors(state)` gives the states one step away; every state is yielded once.
    It is lazy, so `takewhile` or `next` stop the search early.
    """
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        state, distance = queue.popleft()
        yield state, distance
        for neighbor in neighbors(state):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, distance + 1))


def shortest_distance(
    start: T, neighbors: Callable[[T], Iterable[T]], is_goal: Callable[[T], bool]
) -> int | None:
    """Fewest steps from `start` to a state for which `is_goal(state)` holds."""
    return next((d for state, d in bfs(start, neighbors) if is_goal(state)), None)


def find_cycle(start: T, step: Callable[[T], T]) -> tuple[int, int, list[T]]:
    """Repeatedly apply `step` until a state repeats.

    Returns `(offset, length, states)`: the cycle starts at `states[offset]` and is
    `length` steps long; `states` holds every state before the first repeat.
    """
    seen: dict[T, int] = {}
    states: list[T] = []
    state = start
    while state not in seen:
        seen[state] = len(states)
        states.append(state)
        state = step(state)

    return seen[state], len(states) - seen[state], states


def nth_state(start: T, step: Callable[[T], T], n: int) -> T:
    """The state after `n` steps, skipping ahead once the states start repeating."""
    seen: dict[T, int] = {}
    states: list[T] = []
    state = start
    for i in range(n):
        if state in seen:
            offset = seen[state]
            return states[offset + (n - offset) % (i - offset)]
        seen[state] = i
        states.append(state)
        state = step(state)

    return state


def dijkstra(
    start: T,
    neighbors: Callable[[T], Iterable[tuple[T, int]]],
    is_goal: Callable[[T], bool],
) -> int | None:
    """Lowest total cost from `start` to a state for which `is_goal(state)` holds.

    `neighbors(state)` gives `(next_state, cost)` pairs.
    """
    queue, best, tie = [(0, 0, start)], {start: 0}, count(1)
    while queue:
        cost, _, state = heappop(queue)
        if is_goal(state):
            return cost
        if cost > best[state]:
            continue
        for neighbor, step in neighbors(state):
            if cost + step < best.get(neighbor, cost + step + 1):
                best[neighbor] = cost + step
                heappush(queue, (cost + step, next(tie), neighbor))

    return None


def dijkstra_distances(
    start: T, neighbors: Callable[[T], Iterable[tuple[T, int]]]
) -> dict[T, int]:
    """Lowest total cost from `start` to every reachable state (`start` itself is 0).

    `neighbors(state)` gives `(next_state, cost)` pairs.
    """
    queue, best, tie = [(0, 0, start)], {start: 0}, count(1)
    while queue:
        cost, _, state = heappop(queue)
        if cost > best[state]:
            continue
        for neighbor, step in neighbors(state):
            if cost + step < best.get(neighbor, cost + step + 1):
                best[neighbor] = cost + step
                heappush(queue, (cost + step, next(tie), neighbor))

    return best


def a_star(
    start: T,
    neighbors: Callable[[T], Iterable[tuple[T, int]]],
    is_goal: Callable[[T], bool],
    heuristic: Callable[[T], int],
) -> int | None:
    """Like `dijkstra`, guided by `heuristic(state)`: a lower bound on the cost left.

    For huge state spaces (several robots moving at once) where Dijkstra explores too much.
    """
    queue, best, tie = [(heuristic(start), 0, 0, start)], {start: 0}, count(1)
    while queue:
        _, cost, _, state = heappop(queue)
        if is_goal(state):
            return cost
        if cost > best[state]:
            continue
        for neighbor, step in neighbors(state):
            if cost + step < best.get(neighbor, cost + step + 1):
                best[neighbor] = cost + step
                estimate = cost + step + heuristic(neighbor)
                heappush(queue, (estimate, cost + step, next(tie), neighbor))

    return None
