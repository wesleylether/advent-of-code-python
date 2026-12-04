import re
from dataclasses import dataclass

from modules import List, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Policy:
    low: int
    high: int
    letter: str
    password: str


ParsedData = List[Policy]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .map(lambda line: re.fullmatch(r"(\d+)-(\d+) (\w): (\w+)", line).groups())
        .star_map(
            lambda low, high, letter, password: Policy(
                int(low), int(high), letter, password
            )
        )
    )


def valid_count(policy: Policy) -> bool:
    return policy.low <= policy.password.count(policy.letter) <= policy.high


def valid_position(policy: Policy) -> bool:
    """Exactly one of the two positions (counted from 1) holds the letter."""
    first = policy.password[policy.low - 1] == policy.letter
    second = policy.password[policy.high - 1] == policy.letter
    return first != second


def part_one(data: ParsedData):
    return data.count_if(valid_count)


def part_two(data: ParsedData):
    return data.count_if(valid_position)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
