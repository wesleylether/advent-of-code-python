from modules import List, lines
from modules.advent_of_code import solve

# The value of X during every cycle (index 0 is cycle 1).
ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # addx takes two cycles: a no-op and then the addition.
    changes = lines(data).map(
        lambda line: [0, int(line.split()[1])] if line.startswith("addx") else [0]
    )
    return changes.chain().accumulate(initial=1)


def part_one(data: ParsedData):
    return (
        List([20, 60, 100, 140, 180, 220])
        .map(lambda cycle: cycle * data[cycle - 1])
        .sum()
    )


def part_two(data: ParsedData):
    pixels = List(range(240)).map(lambda c: "#" if abs(data[c] - c % 40) <= 1 else " ")
    return "\n" + pixels.chunk(40).map(List.join).join("\n")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
