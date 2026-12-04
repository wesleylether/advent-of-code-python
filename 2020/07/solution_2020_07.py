import re
from functools import cache

from modules import List, bfs, lines
from modules.advent_of_code import solve

TARGET = "shiny gold"

# Every bag color with the colors (and how many of each) it contains.
ParsedData = dict[str, dict[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return {
        line.split(" bags contain ")[0]: {
            color: int(count)
            for count, color in re.findall(r"(\d+) (\w+ \w+) bag", line)
        }
        for line in lines(data)
    }


def contained_by(rules: ParsedData) -> dict[str, set[str]]:
    """For every color the colors of the bags that directly hold it."""
    return {
        color: {outer for outer, inner in rules.items() if color in inner}
        for color in rules
    }


def part_one(data: ParsedData):
    holders = contained_by(data)
    # Walk up from the shiny gold bag; it does not count itself.
    return List(bfs(TARGET, lambda color: holders[color])).length() - 1


def part_two(data: ParsedData):
    @cache
    def bag_count(color: str) -> int:
        """This bag plus everything inside it."""
        return 1 + sum(n * bag_count(inner) for inner, n in data[color].items())

    return bag_count(TARGET) - 1


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
