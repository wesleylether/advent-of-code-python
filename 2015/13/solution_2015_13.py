import re

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = dict[tuple[str, str], int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    pattern = (
        r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\."
    )
    return (
        lines(data)
        .map(lambda line: re.match(pattern, line).groups())
        .star_map(
            lambda person, sign, units, neighbour: (
                (person, neighbour),
                int(units) if sign == "gain" else -int(units),
            )
        )
        .to_dict()
    )


def happiness(table: List[str], preferences: ParsedData) -> int:
    return (
        (table + table[:1])
        .pairs()
        .star_map(lambda a, b: preferences.get((a, b), 0) + preferences.get((b, a), 0))
        .sum()
    )


def optimal_happiness(people: List[str], preferences: ParsedData) -> int:
    host, guests = people[0], people[1:]
    return (
        guests.permutations(len(guests))
        .map(lambda seating: happiness(List([host]) + seating, preferences))
        .max()
    )


def part_one(data: ParsedData):
    people = List(dict.fromkeys(person for person, _ in data))
    return optimal_happiness(people, data)


def part_two(data: ParsedData):
    people = List(dict.fromkeys(person for person, _ in data))
    return optimal_happiness(people + ["me"], data)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
