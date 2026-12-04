from itertools import accumulate, count, islice
from typing import Iterator

from modules import List, md5
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def interesting_hashes(door_id: str) -> Iterator[str]:
    return (
        digest
        for digest in (md5(f"{door_id}{index}") for index in count())
        if digest.startswith("00000")
    )


def fill(password: dict[int, str], digest: str) -> dict[int, str]:
    position = int(digest[5], 16)
    if position < 8 and position not in password:
        return {**password, position: digest[6]}

    return password


def part_one(data: ParsedData):
    return List(islice(interesting_hashes(data), 8)).map(lambda d: d[5]).join()


def part_two(data: ParsedData):
    password = next(
        password
        for password in accumulate(interesting_hashes(data), fill, initial={})
        if len(password) == 8
    )
    return List(range(8)).map(password.get).join()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
