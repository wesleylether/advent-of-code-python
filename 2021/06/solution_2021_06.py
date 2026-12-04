from modules import List, ints
from modules.advent_of_code import solve

# How many fish have each timer value 0..8.
ParsedData = tuple[int, ...]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    timers = ints(data).counts()
    return tuple(timers[timer] for timer in range(9))


def day(fish: ParsedData) -> ParsedData:
    spawning, *rest = fish
    rest[6] += spawning
    return (*rest, spawning)


def population(fish: ParsedData, days: int) -> int:
    return sum(List(range(days)).reduce(lambda f, _: day(f), fish))


def part_one(data: ParsedData):
    return population(data, 80)


def part_two(data: ParsedData):
    return population(data, 256)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
