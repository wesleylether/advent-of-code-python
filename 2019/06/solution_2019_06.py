from modules import List, lines
from modules.advent_of_code import solve

# Every object with the object it orbits.
ParsedData = dict[str, str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: line.split(")")[::-1]).to_dict()


def path_to_com(orbits: ParsedData, obj: str) -> List[str]:
    path = List()
    while obj in orbits:
        obj = orbits[obj]
        path.append(obj)
    return path


def part_one(data: ParsedData):
    return List(data).map(lambda obj: len(path_to_com(data, obj))).sum()


def part_two(data: ParsedData):
    you, san = path_to_com(data, "YOU"), path_to_com(data, "SAN")
    return len(you.to_set() ^ san.to_set())


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
