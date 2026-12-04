from dataclasses import dataclass

from modules import List, blocks, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Notes:
    rules: dict[str, List[int]]
    mine: List[int]
    nearby: List[List[int]]


ParsedData = Notes


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rules, mine, nearby = blocks(data)
    return Notes(
        {line.split(":")[0]: ints(line, signed=False) for line in lines(rules)},
        ints(mine),
        lines(nearby)[1:].map(ints),
    )


def allows(bounds: List[int], value: int) -> bool:
    low1, high1, low2, high2 = bounds
    return low1 <= value <= high1 or low2 <= value <= high2


def invalid_values(notes: Notes, ticket: List[int]) -> List[int]:
    return ticket.filter(lambda v: not any(allows(b, v) for b in notes.rules.values()))


def field_order(notes: Notes) -> dict[str, int]:
    valid = notes.nearby.filter(lambda ticket: not invalid_values(notes, ticket))
    columns = valid.transpose()
    options = {
        field: {
            i for i, column in columns.enumerate() if column.all(lambda v: allows(b, v))
        }
        for field, b in notes.rules.items()
    }
    # Fields with only one possible column go first; that column is then taken.
    order = {}
    for field in sorted(options, key=lambda f: len(options[f])):
        (order[field],) = options[field] - set(order.values())
    return order


def part_one(data: ParsedData):
    return data.nearby.map(lambda ticket: invalid_values(data, ticket).sum()).sum()


def part_two(data: ParsedData):
    return (
        List(field_order(data).items())
        .filter(lambda item: item[0].startswith("departure"))
        .map(lambda item: data.mine[item[1]])
        .product()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
