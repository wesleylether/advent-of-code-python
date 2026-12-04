from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]

OPERATIONS = {"+": List.sum, "*": List.product}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def part_one(data: ParsedData):
    return (
        data.map(str.split)
        .map(List)
        .transpose()
        .map(lambda problem: OPERATIONS[problem[-1]](problem[:-1].map(int)))
        .sum()
    )


def solve_vertical(columns: List[str]) -> int:
    """Each column is one number (top to bottom) with the operator below it."""
    operator = columns.map(lambda column: column[-1]).join().strip()
    return OPERATIONS[operator](columns.map(lambda column: int(column[:-1])))


def part_two(data: ParsedData):
    width = data.map(len).max()
    return (
        data.map(lambda line: line.ljust(width))
        .transpose()
        .map(List.join)
        .group_runs(lambda column: column.strip() == "")
        .filter(lambda columns: columns[0].strip())
        .map(solve_vertical)
        .sum()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
