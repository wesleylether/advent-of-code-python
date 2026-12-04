from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[tuple]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: tuple(
            int(part) if part.lstrip("+-").isdigit() else part
            for part in line.replace(",", "").split()
        )
    )


def run(program: ParsedData, a: int = 0, b: int = 0) -> dict[str, int]:
    registers = {"a": a, "b": b}
    pointer = 0

    while 0 <= pointer < len(program):
        match program[pointer]:
            case ("hlf", register):
                registers[register] //= 2
            case ("tpl", register):
                registers[register] *= 3
            case ("inc", register):
                registers[register] += 1
            case ("jmp", offset):
                pointer += offset - 1
            case ("jie", register, offset) if registers[register] % 2 == 0:
                pointer += offset - 1
            case ("jio", register, offset) if registers[register] == 1:
                pointer += offset - 1
        pointer += 1

    return registers


def part_one(data: ParsedData, register):
    return run(data)[register]


def part_two(data: ParsedData, register):
    return run(data, a=1)[register]


# Answers
# ==========================================================================
solve(part_one, parse, "b")
solve(part_two, parse, "b")
