from itertools import count, islice

from modules import List
from modules.advent_of_code import solve
from year_modules.assembunny import Assembunny

ParsedData = Assembunny


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Assembunny.from_string(data)


def is_clock(program: Assembunny, a: int, length: int = 20) -> bool:
    return (
        List(islice(program.output(a=a), length))
        .enumerate_map(lambda index, signal: signal == index % 2)
        .all()
    )


def part_one(data: ParsedData):
    return next(a for a in count(1) if is_clock(data, a))


# Answers
# ==========================================================================
solve(part_one, parse)
