import operator

from modules import List, ints, lines
from modules.advent_of_code import solve

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints)


def concat(a: int, b: int) -> int:
    return int(f"{a}{b}")


def is_solvable(equation: List[int], operators) -> bool:
    target, first, *numbers = equation
    results = List(numbers).reduce(
        lambda values, number: {
            result
            for value in values
            for operation in operators
            if (result := operation(value, number)) <= target
        },
        {first},
    )
    return target in results


def calibration(equations: ParsedData, operators) -> int:
    return equations.filter(lambda e: is_solvable(e, operators)).map(List.first).sum()


def part_one(data: ParsedData):
    return calibration(data, (operator.add, operator.mul))


def part_two(data: ParsedData):
    return calibration(data, (operator.add, operator.mul, concat))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
