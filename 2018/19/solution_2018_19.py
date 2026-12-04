from modules import List
from modules.advent_of_code import solve
from year_modules.elfcode import Elfcode

ParsedData = Elfcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Elfcode.from_string(data)


def divisor_sum(number: int) -> int:
    return List(range(1, number + 1)).filter(lambda d: number % d == 0).sum()


def part_one(data: ParsedData):
    return data.run([0] * 6)[0]


def part_two(data: ParsedData):
    # The program sums the divisors of a big number, very slowly. Run only the
    # setup (until it jumps back to instruction 1) and do the sum here.
    return divisor_sum(max(data.run([1, 0, 0, 0, 0, 0], stop_at=1)))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
