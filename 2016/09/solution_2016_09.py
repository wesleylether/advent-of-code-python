import re

from modules import ints
from modules.advent_of_code import solve

ParsedData = str

MARKER = re.compile(r"\(\d+x\d+\)")


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def decompressed_length(text: str, recursive: bool) -> int:
    length, position = 0, 0
    while marker := MARKER.search(text, position):
        size, times = ints(marker[0])
        section = text[marker.end() : marker.end() + size]
        inner = decompressed_length(section, recursive) if recursive else size
        length += marker.start() - position + inner * times
        position = marker.end() + size

    return length + len(text) - position


def part_one(data: ParsedData):
    return decompressed_length(data, recursive=False)


def part_two(data: ParsedData):
    return decompressed_length(data, recursive=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
