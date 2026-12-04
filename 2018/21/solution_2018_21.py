from modules.advent_of_code import solve
from year_modules.elfcode import Elfcode

ParsedData = Elfcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Elfcode.from_string(data)


def halting_values(program: Elfcode):
    """The values register 0 is compared with, in order.

    The program is a slow hash: its inner loop divides by 256 one step at a time.
    This is the same hash with the constants (seed and multiplier) of the input.
    """
    seed, multiplier = program.instructions[7][1], program.instructions[11][2]
    value = 0
    while True:
        rest, value = value | 0x10000, seed
        while True:
            value = ((value + (rest & 0xFF)) & 0xFFFFFF) * multiplier & 0xFFFFFF
            if rest < 256:
                break
            rest //= 256
        yield value


def part_one(data: ParsedData):
    return next(halting_values(data))


def part_two(data: ParsedData):
    # The values repeat eventually; the last new one takes the most instructions.
    seen = {}
    for value in halting_values(data):
        if value in seen:
            return list(seen)[-1]
        seen[value] = True


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
