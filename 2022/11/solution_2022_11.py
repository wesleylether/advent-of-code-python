from dataclasses import dataclass
from math import lcm

from modules import List, blocks, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Monkey:
    items: tuple[int, ...]
    operation: str
    divisor: int
    if_true: int
    if_false: int

    def inspect(self, old: int) -> int:
        return eval(self.operation, {"old": old})


ParsedData = List[Monkey]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def monkey(block: str) -> Monkey:
        rows = lines(block)
        return Monkey(
            tuple(ints(rows[1])),
            rows[2].split("= ")[1],
            *(ints(row).last() for row in rows[3:6]),
        )

    return blocks(data).map(monkey)


def monkey_business(monkeys: ParsedData, rounds: int, relief: bool) -> int:
    # Keeping worry levels modulo all divisors keeps every test the same.
    modulus = lcm(*monkeys.map(lambda m: m.divisor))
    items = monkeys.map(lambda m: list(m.items))
    inspected = [0] * len(monkeys)
    for _ in range(rounds):
        for index, monkey in monkeys.enumerate():
            for item in items[index]:
                worry = monkey.inspect(item)
                worry = worry // 3 if relief else worry % modulus
                target = monkey.if_false if worry % monkey.divisor else monkey.if_true
                items[target].append(worry)
            inspected[index] += len(items[index])
            items[index] = []

    return List(inspected).largest(2).product()


def part_one(data: ParsedData):
    return monkey_business(data, 20, relief=True)


def part_two(data: ParsedData):
    return monkey_business(data, 10_000, relief=False)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
