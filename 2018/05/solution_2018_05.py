from string import ascii_lowercase

from modules import List
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def react(polymer: str) -> int:
    def add(stack: list[str], unit: str) -> list[str]:
        if stack and stack[-1] != unit and stack[-1].lower() == unit.lower():
            stack.pop()
        else:
            stack.append(unit)
        return stack

    return len(List(polymer).reduce(add, []))


def part_one(data: ParsedData):
    return react(data)


def part_two(data: ParsedData):
    return (
        List(ascii_lowercase)
        .map(lambda unit: data.replace(unit, "").replace(unit.upper(), ""))
        .map(react)
        .min()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
