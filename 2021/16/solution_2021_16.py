from dataclasses import dataclass
from math import prod

from modules import List
from modules.advent_of_code import solve

OPERATIONS = {
    0: sum,
    1: prod,
    2: min,
    3: max,
    5: lambda values: int(values[0] > values[1]),
    6: lambda values: int(values[0] < values[1]),
    7: lambda values: int(values[0] == values[1]),
}


@dataclass(frozen=True)
class Packet:
    version: int
    type_id: int
    value: int
    children: List["Packet"]

    def version_sum(self) -> int:
        return self.version + self.children.map(Packet.version_sum).sum()

    def evaluate(self) -> int:
        if self.type_id == 4:
            return self.value
        return OPERATIONS[self.type_id](self.children.map(Packet.evaluate))


ParsedData = Packet


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    bits = "".join(f"{int(char, 16):04b}" for char in data.strip())
    return read(bits, 0)[0]


def read(bits: str, position: int) -> tuple[Packet, int]:
    """The packet starting at `position` and the position after it."""

    def take(count: int) -> int:
        nonlocal position
        position += count
        return int(bits[position - count : position], 2)

    version, type_id = take(3), take(3)
    if type_id == 4:
        value, more = 0, 1
        while more:
            more, value = take(1), value * 16 + take(4)
        return Packet(version, type_id, value, List()), position

    children = List()
    if take(1) == 0:
        end = take(15) + position
        while position < end:
            child, position = read(bits, position)
            children.append(child)
    else:
        for _ in range(take(11)):
            child, position = read(bits, position)
            children.append(child)
    return Packet(version, type_id, 0, children), position


def part_one(data: ParsedData):
    return data.version_sum()


def part_two(data: ParsedData):
    return data.evaluate()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
