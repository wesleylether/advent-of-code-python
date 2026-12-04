import re

from modules import List, lines
from modules.advent_of_code import solve

Position = tuple[int, int]
# Every number with the symbols (char and position) around it.
ParsedData = List[tuple[int, List[tuple[str, Position]]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rows = lines(data)

    def symbols_around(y: int, start: int, end: int) -> List[tuple[str, Position]]:
        return List(
            (rows[ny][nx], (nx, ny))
            for ny in range(max(y - 1, 0), min(y + 2, len(rows)))
            for nx in range(max(start - 1, 0), min(end + 1, len(rows[ny])))
            if rows[ny][nx] != "." and not rows[ny][nx].isdigit()
        )

    return List(
        (int(match[0]), symbols_around(y, match.start(), match.end()))
        for y, row in rows.enumerate()
        for match in re.finditer(r"\d+", row)
    )


def part_one(data: ParsedData):
    return data.filter(lambda number: number[1]).map(lambda number: number[0]).sum()


def part_two(data: ParsedData):
    gears = {}
    for number, symbols in data:
        for symbol, position in symbols:
            if symbol == "*":
                gears.setdefault(position, List()).append(number)
    return List(gears.values()).filter(lambda n: len(n) == 2).map(List.product).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
