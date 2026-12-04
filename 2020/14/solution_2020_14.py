from dataclasses import dataclass

from modules import List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Write:
    mask: str
    address: int
    value: int


ParsedData = List[Write]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # Every mask with the writes below it; each write remembers its mask.
    return (
        List(data.split("mask = ")[1:])
        .map(lines)
        .map(
            lambda group: group[1:]
            .map(ints)
            .star_map(lambda address, value: Write(group[0], address, value))
        )
        .chain()
    )


def apply_mask(number: int, mask: str, keep: str) -> str:
    """The 36 bits of `number`, overwritten by every mask bit that is not `keep`."""
    return (
        List(f"{number:036b}")
        .zip(mask)
        .star_map(lambda bit, mask_bit: bit if mask_bit == keep else mask_bit)
        .join()
    )


def floating(address: str) -> List[int]:
    """Every address the floating bits (X) can make."""
    if "X" not in address:
        return List([int(address, 2)])

    return List("01").map(lambda bit: floating(address.replace("X", bit, 1))).chain()


def part_one(data: ParsedData):
    memory = {w.address: int(apply_mask(w.value, w.mask, "X"), 2) for w in data}
    return sum(memory.values())


def part_two(data: ParsedData):
    memory = {
        address: w.value
        for w in data
        for address in floating(apply_mask(w.address, w.mask, "0"))
    }
    return sum(memory.values())


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
