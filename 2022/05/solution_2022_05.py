from modules import List, blocks, ints, lines, restore_first_line
from modules.advent_of_code import solve

ParsedData = tuple[List[str], List[List[int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    drawing, moves = blocks(data)
    rows = lines(restore_first_line(drawing))[:-1]
    # Crate letters sit at columns 1, 5, 9, ...: read every column bottom up.
    stacks = (
        List(range(1, len(rows[-1]), 4))
        .map(lambda x: rows.map(lambda row: row[x] if x < len(row) else " ").join())
        .map(lambda column: column.strip()[::-1])
    )
    return stacks, lines(moves).map(ints)


def rearrange(data: ParsedData, at_once: bool) -> str:
    stacks, moves = data
    stacks = list(stacks)
    for count, source, target in moves:
        crates = stacks[source - 1][-count:]
        stacks[source - 1] = stacks[source - 1][:-count]
        stacks[target - 1] += crates if at_once else crates[::-1]
    return "".join(stack[-1] for stack in stacks)


def part_one(data: ParsedData):
    return rearrange(data, at_once=False)


def part_two(data: ParsedData):
    return rearrange(data, at_once=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
