from modules import List, digits
from modules.advent_of_code import solve

WIDTH, HEIGHT = 25, 6

ParsedData = List[List[int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return digits(data).chunk(WIDTH * HEIGHT)


def part_one(data: ParsedData):
    layer = data.min(key=lambda layer: layer.count(0))
    return layer.count(1) * layer.count(2)


def part_two(data: ParsedData):
    pixels = data.transpose().map(lambda stack: stack.find(lambda pixel: pixel != 2))
    image = pixels.chunk(WIDTH).map(lambda row: row.map(" #".__getitem__).join())
    return "\n" + image.join("\n")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
