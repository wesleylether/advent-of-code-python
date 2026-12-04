import re
from functools import cache
from itertools import count, islice
from typing import Iterator

from modules import md5
from modules.advent_of_code import solve

ParsedData = str

TRIPLE = re.compile(r"(.)\1\1")


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def keys(salt: str, rounds: int) -> Iterator[int]:
    digest = cache(lambda index: md5(f"{salt}{index}", rounds))
    return (
        index
        for index in count()
        if (triple := TRIPLE.search(digest(index)))
        and any(triple[1] * 5 in digest(i) for i in range(index + 1, index + 1001))
    )


def part_one(data: ParsedData):
    return next(islice(keys(data, 1), 63, None))


def part_two(data: ParsedData):
    return next(islice(keys(data, 2017), 63, None))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
