from collections import defaultdict, deque
from dataclasses import dataclass, field

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[List[str]]


@dataclass
class Program:
    instructions: ParsedData
    registers: defaultdict = field(default_factory=lambda: defaultdict(int))
    inbox: deque = field(default_factory=deque)
    outbox: List[int] = field(default_factory=List)
    pointer: int = 0

    def value(self, operand: str) -> int:
        return self.registers[operand] if operand.isalpha() else int(operand)

    def run(self) -> List[int]:
        """Run until the program waits for input or ends; returns what it sent."""
        self.outbox = List()
        while 0 <= self.pointer < len(self.instructions):
            match self.instructions[self.pointer]:
                case ["snd", x]:
                    self.outbox.append(self.value(x))
                case ["set", x, y]:
                    self.registers[x] = self.value(y)
                case ["add", x, y]:
                    self.registers[x] += self.value(y)
                case ["mul", x, y]:
                    self.registers[x] *= self.value(y)
                case ["mod", x, y]:
                    self.registers[x] %= self.value(y)
                case ["rcv", x]:
                    if not self.inbox:
                        break
                    self.registers[x] = self.inbox.popleft()
                case ["jgz", x, y] if self.value(x) > 0:
                    self.pointer += self.value(y) - 1
            self.pointer += 1

        return self.outbox


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(str.split).map(List)


def part_one(data: ParsedData):
    # Without input the program stops at the first rcv: the last sound played.
    return Program(data).run().last()


def part_two(data: ParsedData):
    zero, one = Program(data), Program(data)
    zero.registers["p"], one.registers["p"] = 0, 1
    sent = 0
    while True:
        from_zero, from_one = zero.run(), one.run()
        if not from_zero and not from_one:
            return sent

        zero.inbox.extend(from_one)
        one.inbox.extend(from_zero)
        sent += len(from_one)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
