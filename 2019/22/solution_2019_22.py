from modules import List, lines
from modules.advent_of_code import solve

# A shuffle moves the card at position p to (a * p + b) % size: (a, b).
Shuffle = tuple[int, int]
ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def technique(line: str) -> Shuffle:
    if line == "deal into new stack":
        return -1, -1
    if line.startswith("cut"):
        return 1, -int(line.split()[-1])
    return int(line.split()[-1]), 0


def shuffle(techniques: ParsedData, size: int) -> Shuffle:
    return techniques.map(technique).reduce(
        lambda total, step: (
            step[0] * total[0] % size,
            (step[0] * total[1] + step[1]) % size,
        ),
        (1, 0),
    )


def repeat(process: Shuffle, times: int, size: int) -> Shuffle:
    """The shuffle done `times` times in a row (a geometric series for b)."""
    a, b = process
    a_times = pow(a, times, size)
    return a_times, b * (a_times - 1) * pow(a - 1, -1, size) % size


def part_one(data: ParsedData, size=10_007, card=2019):
    a, b = shuffle(data, size)
    return (a * card + b) % size


def part_two(data: ParsedData):
    size, times = 119_315_717_514_047, 101_741_582_076_661
    a, b = repeat(shuffle(data, size), times, size)
    return (2020 - b) * pow(a, -1, size) % size


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
