import re
from dataclasses import dataclass

from modules import List, lines
from modules.advent_of_code import solve

@dataclass
class Room:
    name: str
    sector: int
    checksum: str


ParsedData = List[Room]


# Start coding here
# ==========================================================================
def parse_room(line: str) -> Room:
    name, sector, checksum = re.findall(r"^([a-z-]+)-(\d+)\[(\w+)\]$", line)[0]
    return Room(name, int(sector), checksum)


def parse(data) -> ParsedData:
    return lines(data).map(parse_room)


def is_real(room: Room) -> bool:
    counts = List(room.name.replace("-", "")).counts()
    return List(counts).sort(key=lambda c: (-counts[c], c))[:5].join() == room.checksum


def decrypt(room: Room) -> str:
    return (
        List(room.name)
        .map(lambda c: " " if c == "-" else chr((ord(c) - 97 + room.sector) % 26 + 97))
        .join()
    )


def part_one(data: ParsedData):
    return data.filter(is_real).map(lambda room: room.sector).sum()


def part_two(data: ParsedData, target):
    return data.find(lambda room: target in decrypt(room)).sector


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse, "northpole")
