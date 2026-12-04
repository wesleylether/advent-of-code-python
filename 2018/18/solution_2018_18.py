from modules import nth_state
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def change(acre: str, around: str) -> str:
    """New state of an acre given the (up to eight) acres around it."""
    if acre == "." and around.count("|") >= 3:
        return "|"
    if acre == "|" and around.count("#") >= 3:
        return "#"
    if acre == "#" and not ("#" in around and "|" in around):
        return "."
    return acre


def minute(area: str) -> str:
    rows = area.splitlines()

    def around(x: int, y: int) -> str:
        block = "".join(
            row[max(x - 1, 0) : x + 2] for row in rows[max(y - 1, 0) : y + 2]
        )
        return block.replace(rows[y][x], "", 1)

    return "\n".join(
        "".join(change(acre, around(x, y)) for x, acre in enumerate(row))
        for y, row in enumerate(rows)
    )


def resource_value(area: str, minutes: int) -> int:
    final = nth_state(area, minute, minutes)
    return final.count("|") * final.count("#")


def part_one(data: ParsedData):
    return resource_value(data, 10)


def part_two(data: ParsedData):
    return resource_value(data, 1_000_000_000)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
