from collections import defaultdict

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(str.split).map(List)


def run(instructions: ParsedData, a: int = 0, stop_at: int = -1):
    """Run the coprocessor; returns the registers and how often mul was used."""
    registers, pointer, muls = defaultdict(int, a=a), 0, 0

    def value(operand: str) -> int:
        return registers[operand] if operand.isalpha() else int(operand)

    while 0 <= pointer < len(instructions) and pointer != stop_at:
        match instructions[pointer]:
            case ["set", x, y]:
                registers[x] = value(y)
            case ["sub", x, y]:
                registers[x] -= value(y)
            case ["mul", x, y]:
                registers[x] *= value(y)
                muls += 1
            case ["jnz", x, y] if value(x) != 0:
                pointer += value(y) - 1
        pointer += 1

    return registers, muls


def is_composite(number: int) -> bool:
    return any(number % d == 0 for d in range(2, int(number**0.5) + 1))


def part_one(data: ParsedData):
    return run(data)[1]


def part_two(data: ParsedData):
    # The program counts the composite numbers from b to c in steps of the
    # second to last instruction; run only its setup to find b and c.
    registers, _ = run(data, a=1, stop_at=8)
    step = -int(data[-2][2])
    return List(range(registers["b"], registers["c"] + 1, step)).count_if(is_composite)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
