import re

from modules import List
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return List(data.strip().split(","))


def hash_(text: str) -> int:
    return List(text).reduce(lambda value, char: (value + ord(char)) * 17 % 256, 0)


def part_one(data: ParsedData):
    return data.map(hash_).sum()


def part_two(data: ParsedData):
    boxes = [{} for _ in range(256)]
    for step in data:
        label, operation, focal = re.match(r"(\w+)([=-])(\d*)", step).groups()
        box = boxes[hash_(label)]
        if operation == "=":
            box[label] = int(focal)
        else:
            box.pop(label, None)

    return sum(
        (number + 1) * (slot + 1) * focal
        for number, box in enumerate(boxes)
        for slot, focal in enumerate(box.values())
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
