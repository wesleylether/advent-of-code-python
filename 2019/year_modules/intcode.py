from collections import defaultdict, deque
from copy import deepcopy

from modules.data_structures.list import List
from modules.parsing import ints


class Intcode:
    """The Intcode computer of AoC 2019.

    `run(*inputs)` runs until the program halts or needs more input and returns
    the outputs of that run; call it again with more input to continue.
    """

    def __init__(self, program):
        self.memory = defaultdict(int, enumerate(program))
        self.pointer = 0
        self.base = 0
        self.inputs: deque[int] = deque()
        self.halted = False

    @classmethod
    def from_string(cls, data: str) -> "Intcode":
        return cls(ints(data))

    def copy(self) -> "Intcode":
        return deepcopy(self)

    def address(self, offset: int) -> int:
        mode = self.memory[self.pointer] // (10 ** (offset + 1)) % 10
        if mode == 1:
            return self.pointer + offset
        if mode == 2:
            return self.base + self.memory[self.pointer + offset]
        return self.memory[self.pointer + offset]

    def run(self, *inputs: int) -> List[int]:
        self.inputs.extend(inputs)
        memory, outputs = self.memory, List()
        while True:
            opcode = memory[self.pointer] % 100
            a, b, c = (self.address(offset) for offset in (1, 2, 3))
            match opcode:
                case 1:
                    memory[c] = memory[a] + memory[b]
                    self.pointer += 4
                case 2:
                    memory[c] = memory[a] * memory[b]
                    self.pointer += 4
                case 3:
                    if not self.inputs:
                        return outputs
                    memory[a] = self.inputs.popleft()
                    self.pointer += 2
                case 4:
                    outputs.append(memory[a])
                    self.pointer += 2
                case 5:
                    self.pointer = memory[b] if memory[a] else self.pointer + 3
                case 6:
                    self.pointer = memory[b] if not memory[a] else self.pointer + 3
                case 7:
                    memory[c] = int(memory[a] < memory[b])
                    self.pointer += 4
                case 8:
                    memory[c] = int(memory[a] == memory[b])
                    self.pointer += 4
                case 9:
                    self.base += memory[a]
                    self.pointer += 2
                case 99:
                    self.halted = True
                    return outputs

    def ascii(self, text: str = "") -> str:
        """Run with `text` as ASCII input; returns the output as text."""
        return "".join(map(chr, self.run(*map(ord, text))))
