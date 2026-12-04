from modules import List
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def thrust(program: Intcode, phases: List[int]) -> int:
    """Signal of the amplifiers in a loop; without feedback the loop ends after one pass."""
    amplifiers = phases.map(lambda phase: program.copy())
    for amplifier, phase in amplifiers.zip(phases):
        amplifier.run(phase)

    signal = 0
    while not amplifiers.last().halted:
        for amplifier in amplifiers:
            signal = amplifier.run(signal).last()

    return signal


def part_one(data: ParsedData):
    return List(range(5)).permutations(5).map(lambda p: thrust(data, p)).max()


def part_two(data: ParsedData):
    return List(range(5, 10)).permutations(5).map(lambda p: thrust(data, p)).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
