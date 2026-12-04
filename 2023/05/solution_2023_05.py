from modules import List, blocks, ints, lines
from modules.advent_of_code import solve

# The seeds and every map as rules (destination, source, length).
ParsedData = tuple[List[int], List[List[List[int]]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    seeds, *maps = blocks(data)
    return ints(seeds), List(maps).map(lambda m: lines(m)[1:].map(ints))


def map_ranges(ranges: list[tuple[int, int]], rules: List[List[int]]) -> list:
    """Map half-open ranges [start, end) through one map, splitting where needed."""
    result, todo = [], list(ranges)
    while todo:
        start, end = todo.pop()
        for destination, source, length in rules:
            low, high = max(start, source), min(end, source + length)
            if low < high:
                result.append((low - source + destination, high - source + destination))
                if start < low:
                    todo.append((start, low))
                if high < end:
                    todo.append((high, end))
                break
        else:
            result.append((start, end))
    return result


def lowest_location(ranges: list[tuple[int, int]], maps) -> int:
    return min(start for start, _ in maps.reduce(map_ranges, ranges))


def part_one(data: ParsedData):
    seeds, maps = data
    return lowest_location([(seed, seed + 1) for seed in seeds], maps)


def part_two(data: ParsedData):
    seeds, maps = data
    return lowest_location([(s, s + n) for s, n in seeds.chunk(2)], maps)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
