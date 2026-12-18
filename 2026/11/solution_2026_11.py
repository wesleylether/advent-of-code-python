import re
from dataclasses import dataclass

from modules import List, lines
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


def run(data: ParsedData, item: int) -> int:
    return data.reduce(lambda acc, step: step.run(acc), item)


def part_one(data: ParsedData):
    return run(data, 2026)


# Answers
# ==========================================================================
solve(part_one, parse)
