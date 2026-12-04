from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = List[List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return blocks(data).map(lines)


def mirror_row(rows: List[str], smudges: int) -> int:
    """Rows above the mirror line with exactly `smudges` differences, or 0."""
    for line in range(1, len(rows)):
        above, below = rows[:line].reverse(), rows[line:]
        differences = above.zip(below).star_map(
            lambda a, b: sum(x != y for x, y in zip(a, b))
        )
        if differences.sum() == smudges:
            return line
    return 0


def summary(pattern: List[str], smudges: int) -> int:
    columns = pattern.transpose().map(List.join)
    return 100 * mirror_row(pattern, smudges) + mirror_row(columns, smudges)


def part_one(data: ParsedData):
    return data.map(lambda pattern: summary(pattern, 0)).sum()


def part_two(data: ParsedData):
    return data.map(lambda pattern: summary(pattern, 1)).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
