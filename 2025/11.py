from modules import Paths
from modules.advent_of_code import solve


# Start coding here
# ==========================================================================
def parse(data) -> Paths:
    paths = {}
    for line in data.splitlines():
        path, outputs = line.split(": ")
        paths[path] = outputs.split()
    return Paths(paths)


def part_one(data: Paths):
    return data.count_paths("you", "out")


def part_two(data: Paths):
    return data.count_paths_via("svr", "fft", "dac", "out")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
