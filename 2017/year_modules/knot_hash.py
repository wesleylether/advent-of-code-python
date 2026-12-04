from functools import reduce
from operator import xor


def knot(lengths: list[int], size: int = 256, rounds: int = 1) -> list[int]:
    """The list 0..size-1 after `rounds` rounds of knot tying with `lengths` (AoC 2017)."""
    numbers, position, skip = list(range(size)), 0, 0
    for _ in range(rounds):
        for length in lengths:
            indexes = [(position + i) % size for i in range(length)]
            for index, value in zip(indexes, reversed([numbers[i] for i in indexes])):
                numbers[index] = value
            position, skip = (position + length + skip) % size, skip + 1

    return numbers


def knot_hash(text: str) -> str:
    """Hex knot hash of `text`: 64 knot rounds, xor-ed in blocks of 16 (AoC 2017)."""
    numbers = knot([*map(ord, text), 17, 31, 73, 47, 23], rounds=64)
    blocks = (reduce(xor, numbers[i : i + 16]) for i in range(0, 256, 16))
    return "".join(f"{block:02x}" for block in blocks)
