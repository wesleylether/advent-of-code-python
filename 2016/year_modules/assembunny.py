from dataclasses import dataclass
from typing import Generator, Iterator

from modules.data_structures.list import List
from modules.parsing import lines

Instruction = tuple


@dataclass
class Assembunny:
    """The assembunny computer from Advent of Code 2016 (days 12, 23 and 25).

    Supports `cpy`, `inc`, `dec`, `jnz`, `tgl` and `out`. Add and multiply loops
    are recognised and executed in one step.
    """

    program: List[Instruction]

    @classmethod
    def from_string(cls, data: str) -> "Assembunny":
        return cls(
            lines(data).map(
                lambda line: tuple(
                    int(part) if part.lstrip("-").isdigit() else part
                    for part in line.split()
                )
            )
        )

    def run(self, **registers: int) -> dict[str, int]:
        """Run until the program halts and return the registers."""
        steps = self._execute(registers)
        while True:
            try:
                next(steps)
            except StopIteration as halt:
                return halt.value

    def output(self, **registers: int) -> Iterator[int]:
        """The values the program sends with `out`."""
        return self._execute(registers)

    def _execute(self, initial: dict[str, int]) -> Generator[int, None, dict[str, int]]:
        program = list(self.program)
        registers = {"a": 0, "b": 0, "c": 0, "d": 0, **initial}
        pointer = 0

        def value(x):
            return registers[x] if isinstance(x, str) else x

        while 0 <= pointer < len(program):
            match program[pointer : pointer + 6]:
                case [
                    ("cpy", source, c),
                    ("inc", a),
                    ("dec", c2),
                    ("jnz", c3, -2),
                    ("dec", d),
                    ("jnz", d2, -5),
                    *_,
                ] if (
                    c == c2 == c3 and d == d2 and a in registers
                ):
                    registers[a] += value(source) * registers[d]
                    registers[c] = registers[d] = 0
                    pointer += 6
                    continue
                case [("inc", a), ("dec", b), ("jnz", b2, -2), *_] | [
                    ("dec", b),
                    ("inc", a),
                    ("jnz", b2, -2),
                    *_,
                ] if (
                    b == b2 and a in registers and b in registers
                ):
                    registers[a] += registers[b]
                    registers[b] = 0
                    pointer += 3
                    continue

            match program[pointer]:
                case ("cpy", source, target) if target in registers:
                    registers[target] = value(source)
                case ("inc", target) if target in registers:
                    registers[target] += 1
                case ("dec", target) if target in registers:
                    registers[target] -= 1
                case ("jnz", test, offset) if value(test) != 0:
                    pointer += value(offset) - 1
                case ("tgl", offset):
                    target = pointer + value(offset)
                    if 0 <= target < len(program):
                        program[target] = toggle(program[target])
                case ("out", source):
                    yield value(source)
            pointer += 1

        return registers


def toggle(instruction: Instruction) -> Instruction:
    """The instruction after `tgl` hits it."""
    name, *arguments = instruction
    if len(arguments) == 1:
        return ("dec" if name == "inc" else "inc", *arguments)

    return ("cpy" if name == "jnz" else "jnz", *arguments)
