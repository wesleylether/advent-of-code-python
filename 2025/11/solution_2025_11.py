from modules import Paths, lines
from modules.advent_of_code import solve

ParsedData = Paths


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Paths(
        lines(data)
        .map(lambda line: line.split(": "))
        .star_map(lambda device, outputs: (device, outputs.split()))
        .to_dict()
    )


def part_one(data: ParsedData):
    return data.count_paths("you", "out")


def part_two(data: ParsedData):
    return data.count_paths_via("svr", "fft", "dac", "out")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
