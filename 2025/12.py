import re

from modules import Flip, List, blocks, lines
from modules.advent_of_code import dd, pp, solve

ParsedData = tuple[dict, List[tuple[tuple[int, int], List[int]]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    shapes = {}
    regions = List()
    for block in blocks(data):
        rows = lines(block)
        if re.match(r"\d:", rows[0]):
            # TODO: work in progress, exploring flips before storing the shapes
            initial_shape = List([(0, 1, 1), (0, 0, 0), (0, 0, 0)])
            pp(initial_shape)
            pp(initial_shape.flip(Flip.Horizontal))
            pp(initial_shape.flip(Flip.Vertical))

            dd("")
        else:
            for region in rows:
                size, presents = region.split(": ")
                x, y = map(int, size.split("x"))
                regions.append(((x, y), List(map(int, presents.split()))))

    return shapes, regions


def part_one(data: ParsedData):
    dd(data)


# Answers
# ==========================================================================
solve(part_one, parse)
