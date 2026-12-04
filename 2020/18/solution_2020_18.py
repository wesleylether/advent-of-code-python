import operator
import re

from modules import List, lines
from modules.advent_of_code import solve

OPERATORS = {"+": operator.add, "*": operator.mul}

ParsedData = List[List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: List(re.findall(r"\d+|[+*()]", line)))


def evaluate(tokens: List[str], precedence: dict[str, int]) -> int:
    """Shunting-yard evaluation with the given operator precedence."""
    values, operators = [], []

    def apply():
        b, a = values.pop(), values.pop()
        values.append(OPERATORS[operators.pop()](a, b))

    for token in tokens:
        if token.isdigit():
            values.append(int(token))
        elif token == "(":
            operators.append(token)
        elif token == ")":
            while operators[-1] != "(":
                apply()
            operators.pop()
        else:
            while (
                operators
                and operators[-1] != "("
                and precedence[operators[-1]] >= precedence[token]
            ):
                apply()
            operators.append(token)
    while operators:
        apply()

    return values[0]


def part_one(data: ParsedData):
    return data.map(lambda tokens: evaluate(tokens, {"+": 1, "*": 1})).sum()


def part_two(data: ParsedData):
    return data.map(lambda tokens: evaluate(tokens, {"+": 2, "*": 1})).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
