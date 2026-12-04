from modules import List, lines
from modules.advent_of_code import solve

SWAP = {"jmp": "nop", "nop": "jmp"}

ParsedData = List[tuple[str, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .map(str.split)
        .star_map(lambda operation, argument: (operation, int(argument)))
    )


def run(program: ParsedData) -> tuple[int, bool]:
    """The accumulator when an instruction is about to run twice or the program
    ends, and whether it ended (instead of looping forever)."""
    accumulator, pointer, seen = 0, 0, set()
    while pointer < len(program) and pointer not in seen:
        seen.add(pointer)
        operation, argument = program[pointer]
        if operation == "acc":
            accumulator += argument
        pointer += argument if operation == "jmp" else 1

    return accumulator, pointer >= len(program)


def repaired(program: ParsedData, index: int) -> ParsedData:
    """The program with the jmp or nop at `index` swapped."""
    operation, argument = program[index]
    return program[:index] + List([(SWAP[operation], argument)]) + program[index + 1 :]


def part_one(data: ParsedData):
    accumulator, _ = run(data)
    return accumulator


def part_two(data: ParsedData):
    return (
        List(range(len(data)))
        .filter(lambda index: data[index][0] in SWAP)
        .map(lambda index: run(repaired(data, index)))
        .star_filter(lambda _, ended: ended)
        .first()[0]
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
