import re
from collections import defaultdict

from modules import List, lines
from modules.advent_of_code import solve

# Every step with the steps that must be finished before it.
ParsedData = dict[str, set[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    requirements = defaultdict(set)
    for before, after in lines(data).map(lambda line: re.findall(r" ([A-Z]) ", line)):
        requirements[after].add(before)
        requirements[before]

    return dict(requirements)


def assemble(requirements: ParsedData, workers: int, base: int) -> tuple[str, int]:
    """Order in which the steps finish and the time it takes."""
    done, working, time = "", {}, 0
    while len(done) < len(requirements):
        available = List(requirements).filter(
            lambda s: s not in done
            and s not in working
            and requirements[s] <= set(done)
        )
        for step in available.sort()[: workers - len(working)]:
            working[step] = time + base + ord(step) - ord("A") + 1

        time = min(working.values())
        finished = List(working).filter(lambda s: working[s] == time).sort()
        done += finished.join()
        for step in finished:
            del working[step]

    return done, time


def part_one(data: ParsedData):
    return assemble(data, 1, 0)[0]


def part_two(data: ParsedData, workers=5, base=60):
    return assemble(data, workers, base)[1]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
