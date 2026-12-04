from modules import List, lines
from modules.advent_of_code import solve

# Per digit: (pushes, the x offset, the y offset) of its block of 18 instructions.
ParsedData = List[tuple[bool, int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .chunk(18)
        .map(
            lambda block: (
                block[4].endswith(" 1"),
                int(block[5].split()[-1]),
                int(block[15].split()[-1]),
            )
        )
    )


def model_number(blocks: ParsedData, largest: bool) -> int:
    # z works like a stack in base 26. A block that pushes stores digit + y;
    # a block that pops only keeps z small when its digit equals the popped
    # value + x. That pairs up the digits: digit[j] = digit[i] + y[i] + x[j].
    digits, stack = [0] * len(blocks), []
    for j, (pushes, x, y) in blocks.enumerate():
        if pushes:
            stack.append((j, y))
            continue
        i, offset = stack.pop()
        difference = offset + x
        if largest:
            digits[i] = min(9, 9 - difference)
        else:
            digits[i] = max(1, 1 - difference)
        digits[j] = digits[i] + difference

    return int("".join(map(str, digits)))


def part_one(data: ParsedData):
    return model_number(data, largest=True)


def part_two(data: ParsedData):
    return model_number(data, largest=False)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
