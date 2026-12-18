import re
from dataclasses import dataclass
from math import inf

from modules import List, lines, merge_ranges
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Instruction:
    subtract: bool
    value: int
    condition: str | None = None
    limit: int = 0

    def run(self, acc: int) -> int:
        """The accumulator after this instruction (unchanged when the condition fails)."""
        if self.condition == "<" and not acc < self.limit:
            return acc
        if self.condition == ">" and not acc > self.limit:
            return acc
        return self.value - acc if self.subtract else acc + self.value

    def preimage(self, ranges: List[tuple]) -> List[tuple]:
        """Every accumulator value before this instruction that ends up in `ranges`.

        Ranges are inclusive `(low, high)`. A value either runs the instruction (and was
        `value - acc` or `acc - value` before) or skips it (and stays the same).
        """
        if self.condition == "<":
            runs, skips = (-inf, self.limit - 1), (self.limit, inf)
        elif self.condition == ">":
            runs, skips = (self.limit + 1, inf), (-inf, self.limit)
        else:
            runs, skips = (-inf, inf), (inf, -inf)
        return merge_ranges(
            (
                ranges.map(self.undo).map(lambda r: overlap(r, runs))
                + ranges.map(lambda r: overlap(r, skips))
            ).filter(lambda r: r[0] <= r[1])
        )

    def undo(self, low_high: tuple) -> tuple:
        low, high = low_high
        if self.subtract:
            return self.value - high, self.value - low
        return low - self.value, high - self.value


ParsedData = List[Instruction]

PATTERN = re.compile(
    r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?"
)


# Start coding here
# ==========================================================================
def instruction(line: str) -> Instruction:
    add, subtract, condition, limit = PATTERN.fullmatch(line).groups()
    return Instruction(
        subtract is not None, int(add or subtract), condition, int(limit or 0)
    )


def parse(data) -> ParsedData:
    return lines(data).map(instruction)


def overlap(a: tuple, b: tuple) -> tuple:
    """The overlap of two inclusive ranges (empty when low > high)."""
    return max(a[0], b[0]), min(a[1], b[1])


def run(data: ParsedData, item: int) -> int:
    return data.reduce(lambda acc, step: step.run(acc), item)


def part_one(data: ParsedData):
    return run(data, 2026)


def part_two(data: ParsedData):
    """Walk the program backwards from 2026: the values that reach it stay a few ranges."""
    return (
        data.reverse()
        .reduce(lambda ranges, step: step.preimage(ranges), List([(2026, 2026)]))
        .star_map(lambda low, high: high - low + 1)
        .sum()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
