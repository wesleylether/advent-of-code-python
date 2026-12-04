from dataclasses import dataclass

from modules import List, blocks, ints
from modules.advent_of_code import solve
from year_modules.elfcode import OPCODES, execute


@dataclass(frozen=True)
class Sample:
    before: list[int]
    instruction: List[int]
    after: list[int]

    def candidates(self) -> set[str]:
        """The opcodes that would turn `before` into `after`."""
        _, a, b, c = self.instruction
        return {
            opcode
            for opcode in OPCODES
            if execute(opcode, self.before, a, b, c) == self.after
        }


ParsedData = tuple[List[Sample], List[List[int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    samples, program = data.split("\n\n\n\n")
    return (
        blocks(samples)
        .map(ints)
        .map(lambda n: Sample(list(n[:4]), n[4:8], list(n[8:]))),
        List(program.splitlines()).map(ints),
    )


def decode(samples: List[Sample]) -> dict[int, str]:
    options = {}
    for sample in samples:
        number = sample.instruction[0]
        options[number] = options.get(number, set(OPCODES)) & sample.candidates()

    known = {}
    while options:
        number, (opcode,) = next((n, o) for n, o in options.items() if len(o) == 1)
        known[number] = opcode
        del options[number]
        for remaining in options.values():
            remaining.discard(opcode)

    return known


def part_one(data: ParsedData):
    samples, _ = data
    return samples.count_if(lambda sample: len(sample.candidates()) >= 3)


def part_two(data: ParsedData):
    samples, program = data
    opcodes = decode(samples)
    return program.reduce(
        lambda registers, n: execute(opcodes[n[0]], registers, *n[1:]), [0, 0, 0, 0]
    )[0]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
