from dataclasses import dataclass
from typing import Callable

from modules.data_structures.list import List

Registers = list[int]

# The sixteen opcodes of the wrist device (AoC 2018): op(registers, a, b) -> value for c.
OPCODES: dict[str, Callable[[Registers, int, int], int]] = {
    "addr": lambda r, a, b: r[a] + r[b],
    "addi": lambda r, a, b: r[a] + b,
    "mulr": lambda r, a, b: r[a] * r[b],
    "muli": lambda r, a, b: r[a] * b,
    "banr": lambda r, a, b: r[a] & r[b],
    "bani": lambda r, a, b: r[a] & b,
    "borr": lambda r, a, b: r[a] | r[b],
    "bori": lambda r, a, b: r[a] | b,
    "setr": lambda r, a, b: r[a],
    "seti": lambda r, a, b: a,
    "gtir": lambda r, a, b: int(a > r[b]),
    "gtri": lambda r, a, b: int(r[a] > b),
    "gtrr": lambda r, a, b: int(r[a] > r[b]),
    "eqir": lambda r, a, b: int(a == r[b]),
    "eqri": lambda r, a, b: int(r[a] == b),
    "eqrr": lambda r, a, b: int(r[a] == r[b]),
}


def execute(opcode: str, registers: Registers, a: int, b: int, c: int) -> Registers:
    """Registers after one instruction (a new list)."""
    result = list(registers)
    result[c] = OPCODES[opcode](registers, a, b)
    return result


@dataclass(frozen=True)
class Elfcode:
    """A wrist device program with an instruction pointer register (AoC 2018 19 and 21)."""

    ip: int
    instructions: List[tuple[str, int, int, int]]

    @classmethod
    def from_string(cls, data: str) -> "Elfcode":
        header, *lines = data.strip().splitlines()
        instructions = (
            List(lines)
            .map(str.split)
            .map(lambda parts: (parts[0], *map(int, parts[1:])))
        )
        return cls(int(header.split()[1]), instructions)

    def run(self, registers: Registers, stop_at: int | None = None) -> Registers:
        """Run until the program halts or the pointer reaches `stop_at`."""
        registers, pointer = list(registers), registers[self.ip]
        while 0 <= pointer < len(self.instructions) and pointer != stop_at:
            registers[self.ip] = pointer
            opcode, a, b, c = self.instructions[pointer]
            registers[c] = OPCODES[opcode](registers, a, b)
            pointer = registers[self.ip] + 1

        return registers
