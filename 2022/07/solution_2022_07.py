from collections import defaultdict

from modules import List, lines
from modules.advent_of_code import solve

# The total size of every directory.
ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    sizes, path = defaultdict(int), []
    for line in lines(data):
        match line.split():
            case ["$", "cd", "/"]:
                path = []
            case ["$", "cd", ".."]:
                path.pop()
            case ["$", "cd", name]:
                path.append(name)
            case [size, _] if size.isdigit():
                for depth in range(len(path) + 1):
                    sizes[tuple(path[:depth])] += int(size)
    return List(sizes.values())


def part_one(data: ParsedData):
    return data.filter(lambda size: size <= 100_000).sum()


def part_two(data: ParsedData):
    needed = data.max() - 40_000_000
    return data.filter(lambda size: size >= needed).min()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
