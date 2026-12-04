from modules import Grid, List
from modules.advent_of_code import solve
from year_modules.knot_hash import knot_hash

ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rows = List(range(128)).map(lambda row: knot_hash(f"{data.strip()}-{row}"))
    bits = rows.map(lambda row: f"{int(row, 16):0128b}")
    return Grid.from_string(bits.join("\n").replace("1", "#").replace("0", "."))


def part_one(data: ParsedData):
    return data.count_value("#")


def part_two(data: ParsedData):
    return data.regions().count_if(lambda region: data[next(iter(region))] == "#")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
