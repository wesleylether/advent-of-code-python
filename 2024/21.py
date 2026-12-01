from functools import cache
from itertools import permutations

from modules import Direction, List, lines
from modules.advent_of_code import solve

ParsedData = List[str]

NUMPAD = {
    "7": (0, 0),
    "8": (1, 0),
    "9": (2, 0),
    "4": (0, 1),
    "5": (1, 1),
    "6": (2, 1),
    "1": (0, 2),
    "2": (1, 2),
    "3": (2, 2),
    ".": (0, 3),
    "0": (1, 3),
    "A": (2, 3),
}
KEYPAD = {
    ".": (0, 0),
    "^": (1, 0),
    "A": (2, 0),
    "<": (0, 1),
    "v": (1, 1),
    ">": (2, 1),
}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def crosses_gap(start, moves: tuple[str, ...], gap) -> bool:
    return gap in List(moves).accumulate(
        lambda position, arrow: Direction.from_arrow(arrow).move(position), start
    )


def paths(start, end, gap) -> List[str]:
    """Every shortest key sequence from `start` to `end` that avoids the gap."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    moves = ("v" if dy > 0 else "^") * abs(dy) + ("<" if dx < 0 else ">") * abs(dx)
    return (
        List(set(permutations(moves)))
        .filter(lambda option: not crosses_gap(start, option, gap))
        .map(lambda option: "".join(option) + "A")
    )


@cache
def presses(code: str, robots: int, depth: int = 0) -> int:
    pad = NUMPAD if depth == 0 else KEYPAD
    positions = List([pad["A"]]) + List(code).map(pad.get)
    options = positions.pairs().star_map(lambda a, b: paths(a, b, pad["."]))
    if depth == robots:
        return options.map(lambda o: len(o[0])).sum()

    return options.map(
        lambda o: o.map(lambda p: presses(p, robots, depth + 1)).min()
    ).sum()


def complexity(codes: ParsedData, robots: int) -> int:
    return codes.map(lambda code: presses(code, robots) * int(code[:-1])).sum()


def part_one(data: ParsedData):
    return complexity(data, 2)


def part_two(data: ParsedData):
    return complexity(data, 25)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
