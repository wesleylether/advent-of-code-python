import operator
from collections import defaultdict
from dataclasses import dataclass

from modules import List, lines
from modules.advent_of_code import solve

COMPARE = {
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
    "==": operator.eq,
    "!=": operator.ne,
}


@dataclass(frozen=True)
class Instruction:
    register: str
    amount: int
    condition_register: str
    compare: str
    value: int


ParsedData = List[Instruction]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def instruction(line: str) -> Instruction:
        register, change, amount, _, condition_register, compare, value = line.split()
        sign = 1 if change == "inc" else -1
        return Instruction(
            register, sign * int(amount), condition_register, compare, int(value)
        )

    return lines(data).map(instruction)


def largest_values(instructions: ParsedData) -> List[int]:
    """The largest register value after every instruction."""
    registers = defaultdict(int)

    def execute(instruction: Instruction) -> int:
        condition = registers[instruction.condition_register]
        if COMPARE[instruction.compare](condition, instruction.value):
            registers[instruction.register] += instruction.amount
        return max(registers.values())

    return instructions.map(execute)


def part_one(data: ParsedData):
    return largest_values(data).last()


def part_two(data: ParsedData):
    return largest_values(data).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
