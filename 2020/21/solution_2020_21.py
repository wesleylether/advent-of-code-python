import re

from modules import List, lines
from modules.advent_of_code import solve

# Every food as (ingredients, allergens).
ParsedData = List[tuple[set[str], set[str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def food(line: str):
        ingredients, allergens = re.match(r"(.+) \(contains (.+)\)", line).groups()
        return set(ingredients.split()), set(allergens.split(", "))

    return lines(data).map(food)


def candidates(foods: ParsedData) -> dict[str, set[str]]:
    """Per allergen the ingredients that are in every food listing it."""
    allergens = set().union(*(a for _, a in foods))
    return {
        allergen: set.intersection(*(i for i, a in foods if allergen in a))
        for allergen in allergens
    }


def part_one(data: ParsedData):
    suspicious = set().union(*candidates(data).values())
    return data.map(lambda food: len(food[0] - suspicious)).sum()


def part_two(data: ParsedData):
    options, dangerous = candidates(data), {}
    while options:
        allergen = next(a for a, i in options.items() if len(i) == 1)
        dangerous[allergen] = options.pop(allergen).pop()
        for ingredients in options.values():
            ingredients.discard(dangerous[allergen])

    return ",".join(dangerous[allergen] for allergen in sorted(dangerous))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
