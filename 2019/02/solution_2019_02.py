from modules import List, ints
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return ints(data)


def run(program: ParsedData, noun: int, verb: int) -> int:
    computer = Intcode([program[0], noun, verb, *program[3:]])
    computer.run()
    return computer.memory[0]


def part_one(data: ParsedData):
    return run(data, 12, 2)


def part_two(data: ParsedData):
    noun, verb = (
        List(range(100))
        .cartesian(range(100))
        .find(lambda pair: run(data, *pair) == 19690720)
    )
    return 100 * noun + verb


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
