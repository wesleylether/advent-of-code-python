from modules import List, lines
from modules.advent_of_code import solve

Pattern = tuple[str, ...]
ParsedData = dict[Pattern, Pattern]
START = (".#.", "..#", "###")


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rules = {}
    for line in lines(data):
        source, target = (tuple(side.split("/")) for side in line.split(" => "))
        for variant in variants(source):
            rules[variant] = target

    return rules


def variants(pattern: Pattern) -> List[Pattern]:
    return List(pattern).orientations().map(lambda rows: tuple(map("".join, rows)))


def enhance(rules: ParsedData, image: Pattern) -> Pattern:
    size = 2 if len(image) % 2 == 0 else 3
    blocks = range(0, len(image), size)
    return tuple(
        "".join(rows)
        for y in blocks
        for rows in zip(
            *(
                rules[tuple(row[x : x + size] for row in image[y : y + size])]
                for x in blocks
            )
        )
    )


def pixels_on(rules: ParsedData, iterations: int) -> int:
    image = List(range(iterations)).reduce(lambda img, _: enhance(rules, img), START)
    return "".join(image).count("#")


def part_one(data: ParsedData, iterations=5):
    return pixels_on(data, iterations)


def part_two(data: ParsedData):
    return pixels_on(data, 18)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
