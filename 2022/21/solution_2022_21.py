import operator
from fractions import Fraction

from modules import lines
from modules.advent_of_code import solve

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}

# Every monkey with its number or its job (left, operator, right).
ParsedData = dict[str, int | tuple[str, str, str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    monkeys = {}
    for line in lines(data):
        name, job = line.split(": ")
        monkeys[name] = int(job) if job.isdigit() else tuple(job.split())
    return monkeys


def yell(monkeys: ParsedData, name: str, human):
    if name == "humn" and human is not None:
        return human
    job = monkeys[name]
    if isinstance(job, int):
        return Fraction(job)
    left, op, right = job
    return OPERATIONS[op](yell(monkeys, left, human), yell(monkeys, right, human))


def part_one(data: ParsedData):
    return int(yell(data, "root", None))


def part_two(data: ParsedData):
    # The difference at root is linear in the human's number: two guesses
    # give the line, and its zero is the answer.
    left, _, right = data["root"]

    def difference(human: int) -> Fraction:
        return yell(data, left, human) - yell(data, right, human)

    at_zero, at_one = difference(0), difference(1)
    return int(-at_zero / (at_one - at_zero))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
