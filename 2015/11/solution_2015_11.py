import re
from string import ascii_lowercase

from modules import List
from modules.advent_of_code import solve

ParsedData = str

STRAIGHTS = List(ascii_lowercase).window(3).map(List.join).join("|")


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def is_valid(password: str) -> bool:
    return (
        re.search(STRAIGHTS, password) is not None
        and re.search(r"[iol]", password) is None
        and len(re.findall(r"(.)\1", password)) >= 2
    )


def increment(password: str) -> str:
    head, last = password[:-1], password[-1]
    if last == "z":
        return increment(head) + "a" if head else "a"

    return head + chr(ord(last) + 1)


def next_valid(password: str) -> str:
    while not is_valid(password):
        password = increment(password)

    return password


def part_one(data: ParsedData):
    return next_valid(data)


def part_two(data: ParsedData):
    return next_valid(increment(part_one(data)))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
