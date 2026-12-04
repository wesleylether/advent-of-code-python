from modules import List, blocks, ints
from modules.advent_of_code import solve

ParsedData = tuple[List[int], List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    registers, program = blocks(data)
    return ints(registers), ints(program)


def run(program: List[int], a: int, b: int = 0, c: int = 0) -> List[int]:
    output, pointer = List(), 0

    while pointer < len(program):
        opcode, literal = program[pointer], program[pointer + 1]
        combo = [0, 1, 2, 3, a, b, c][literal] if literal < 7 else None
        pointer += 2
        match opcode:
            case 0:
                a >>= combo
            case 1:
                b ^= literal
            case 2:
                b = combo & 7
            case 3 if a:
                pointer = literal
            case 4:
                b ^= c
            case 5:
                output.append(combo & 7)
            case 6:
                b = a >> combo
            case 7:
                c = a >> combo

    return output


def part_one(data: ParsedData):
    registers, program = data
    return run(program, *registers).join(",")


def part_two(data: ParsedData):
    """Build register A three bits at a time, matching the program from the end."""
    _, program = data
    candidates = List([0])
    for length in range(1, len(program) + 1):
        candidates = (
            candidates.cartesian(List(range(8)))
            .star_map(lambda a, bits: a * 8 + bits)
            .filter(lambda a: run(program, a) == program[-length:])
        )

    return candidates.min()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
