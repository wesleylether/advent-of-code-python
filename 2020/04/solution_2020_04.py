import re

from modules import List, blocks
from modules.advent_of_code import solve


def valid_height(height: str) -> bool:
    match = re.fullmatch(r"(\d+)(cm|in)", height)
    if not match:
        return False

    value, unit = int(match[1]), match[2]
    return 150 <= value <= 193 if unit == "cm" else 59 <= value <= 76


RULES = {
    "byr": lambda value: 1920 <= int(value) <= 2002,
    "iyr": lambda value: 2010 <= int(value) <= 2020,
    "eyr": lambda value: 2020 <= int(value) <= 2030,
    "hgt": valid_height,
    "hcl": lambda value: re.fullmatch(r"#[0-9a-f]{6}", value) is not None,
    "ecl": lambda value: value in {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"},
    "pid": lambda value: re.fullmatch(r"\d{9}", value) is not None,
}

ParsedData = List[dict[str, str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return blocks(data).map(lambda passport: dict(re.findall(r"(\w+):(\S+)", passport)))


def has_fields(passport: dict[str, str]) -> bool:
    return RULES.keys() <= passport.keys()


def is_valid(passport: dict[str, str]) -> bool:
    return has_fields(passport) and all(
        rule(passport[field]) for field, rule in RULES.items()
    )


def part_one(data: ParsedData):
    return data.count_if(has_fields)


def part_two(data: ParsedData):
    return data.count_if(is_valid)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
