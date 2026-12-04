from modules.advent_of_code import solve
from year_modules.intcode import Intcode

# Jump when there is a hole in the next three tiles and ground to land on (D).
WALK = """NOT A J
NOT B T
OR T J
NOT C T
OR T J
AND D J
WALK
"""
# The same, but only when after landing it can step (E) or jump again (H).
RUN = """NOT A J
NOT B T
OR T J
NOT C T
OR T J
AND D J
NOT E T
NOT T T
OR H T
AND T J
RUN
"""

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def hull_damage(program: Intcode, script: str) -> int:
    return program.copy().run(*map(ord, script)).last()


def part_one(data: ParsedData):
    return hull_damage(data, WALK)


def part_two(data: ParsedData):
    return hull_damage(data, RUN)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
