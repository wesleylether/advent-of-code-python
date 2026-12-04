import re

from modules import List, lines
from modules.advent_of_code import solve

# Per guard every minute they were asleep, once for each night.
ParsedData = dict[int, List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    asleep: ParsedData = {}
    for line in lines(data).sort():
        minute = int(line[15:17])
        if guard := re.search(r"#(\d+)", line):
            current = asleep.setdefault(int(guard[1]), List())
        elif "falls" in line:
            start = minute
        else:
            current.extend(range(start, minute))

    return asleep


def strategy(asleep: ParsedData, key) -> int:
    guard = List(asleep).filter(lambda g: asleep[g]).max(key=lambda g: key(asleep[g]))
    return guard * asleep[guard].most_common(1).first()


def part_one(data: ParsedData):
    return strategy(data, len)


def part_two(data: ParsedData):
    return strategy(data, lambda minutes: minutes.counts().most_common(1)[0][1])


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
