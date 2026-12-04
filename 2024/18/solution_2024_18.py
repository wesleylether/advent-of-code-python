from bisect import bisect_left
from collections import deque

from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[int, ...]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def shortest_path(corrupted: set, width: int, height: int) -> int | None:
    end = (width - 1, height - 1)
    distances, queue = {(0, 0): 0}, deque([(0, 0)])

    while queue:
        x, y = position = queue.popleft()
        if position == end:
            return distances[position]

        for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            nx, ny = neighbor
            if (
                0 <= nx < width
                and 0 <= ny < height
                and neighbor not in corrupted
                and neighbor not in distances
            ):
                distances[neighbor] = distances[position] + 1
                queue.append(neighbor)

    return None


def part_one(data: ParsedData, width, height, byte_count):
    return shortest_path(data[:byte_count].to_set(), width, height)


def part_two(data: ParsedData, width, height, byte_count):
    blocked = bisect_left(
        range(len(data)),
        True,
        lo=byte_count,
        key=lambda i: shortest_path(data[: i + 1].to_set(), width, height) is None,
    )
    return List(data[blocked]).join(",")


# Answers
# ==========================================================================
solve(part_one, parse, width=71, height=71, byte_count=1024)
solve(part_two, parse, width=71, height=71, byte_count=1024)
