from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def distance(reindeer: List[int], seconds: int) -> int:
    speed, fly_time, rest_time = reindeer
    cycles, remaining = divmod(seconds, fly_time + rest_time)
    return speed * (fly_time * cycles + min(fly_time, remaining))


def leaders(distances: List[int]) -> List[int]:
    best = distances.max()
    return distances.map(lambda d: int(d == best))


def part_one(data: ParsedData, seconds):
    return data.map(lambda reindeer: distance(reindeer, seconds)).max()


def part_two(data: ParsedData, seconds):
    return (
        List(range(1, seconds + 1))
        .map(lambda second: leaders(data.map(lambda r: distance(r, second))))
        .transpose()
        .map(List.sum)
        .max()
    )


# Answers
# ==========================================================================
solve(part_one, parse, 2503)
solve(part_two, parse, 2503)
