import re

from modules import List, lines
from modules.advent_of_code import solve

LIMITS = {"red": 12, "green": 13, "blue": 14}

# Per game the most cubes of each color shown at once.
ParsedData = List[dict[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def game(line: str) -> dict[str, int]:
        most = {"red": 0, "green": 0, "blue": 0}
        for count, color in re.findall(r"(\d+) (\w+)", line):
            most[color] = max(most[color], int(count))
        return most

    return lines(data).map(game)


def part_one(data: ParsedData):
    return data.enumerate_map(
        lambda i, game: i + 1 if all(game[c] <= LIMITS[c] for c in LIMITS) else 0
    ).sum()


def part_two(data: ParsedData):
    return data.map(lambda game: List(game.values()).product()).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
