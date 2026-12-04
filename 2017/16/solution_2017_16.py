from modules import List, nth_state
from modules.advent_of_code import solve

ParsedData = List[str]
PROGRAMS = "abcdefghijklmnop"


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip().split(","))


def move(programs: str, step: str) -> str:
    match step[0], step[1:].split("/"):
        case "s", [size]:
            return programs[-int(size) :] + programs[: -int(size)]
        case "x", [a, b]:
            a, b = sorted((int(a), int(b)))
            return (
                programs[:a]
                + programs[b]
                + programs[a + 1 : b]
                + programs[a]
                + programs[b + 1 :]
            )
        case "p", [a, b]:
            return programs.translate(str.maketrans(a + b, b + a))


def dance(moves: ParsedData, programs: str) -> str:
    return moves.reduce(move, programs)


def part_one(data: ParsedData, programs=PROGRAMS):
    return dance(data, programs)


def part_two(data: ParsedData, programs=PROGRAMS, dances=1_000_000_000):
    return nth_state(programs, lambda state: dance(data, state), dances)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
