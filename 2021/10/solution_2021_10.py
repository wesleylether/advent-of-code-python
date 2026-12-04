from modules import List, lines
from modules.advent_of_code import solve

PAIRS = {"(": ")", "[": "]", "{": "}", "<": ">"}
ERROR_SCORE = {")": 3, "]": 57, "}": 1197, ">": 25137}
COMPLETION_SCORE = {")": 1, "]": 2, "}": 3, ">": 4}

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def check(line: str) -> tuple[str | None, str]:
    """The first illegal character (or None) and the closers still expected."""
    expected = []
    for char in line:
        if char in PAIRS:
            expected.append(PAIRS[char])
        elif char != expected.pop():
            return char, ""
    return None, "".join(reversed(expected))


def part_one(data: ParsedData):
    return data.map(check).filter(lambda c: c[0]).map(lambda c: ERROR_SCORE[c[0]]).sum()


def part_two(data: ParsedData):
    return (
        data.map(check)
        .filter(lambda c: c[0] is None)
        .map(lambda c: List(c[1]).reduce(lambda s, ch: s * 5 + COMPLETION_SCORE[ch], 0))
        .median()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
