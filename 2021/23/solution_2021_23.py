import re

from modules import dijkstra
from modules.advent_of_code import solve

COST = {"A": 1, "B": 10, "C": 100, "D": 1000}
DOORS = (2, 4, 6, 8)
UNFOLDED = ("DD", "CB", "BA", "AC")

# The hallway and the rooms (top to bottom) of A, B, C and D.
State = tuple[str, tuple[str, ...]]
ParsedData = tuple[str, ...]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    letters = re.findall(r"[A-D]", data)
    return tuple("".join(letters[room::4]) for room in range(4))


def moves(state: State):
    hallway, rooms = state

    def clear(start: int, end: int) -> bool:
        low, high = sorted((start, end))
        return all(hallway[i] == "." for i in range(low, high + 1) if i != start)

    # From the hallway straight into its own room, when only its own kind is there.
    for position, amphipod in enumerate(hallway):
        room = "ABCD".find(amphipod)
        if room < 0 or rooms[room].strip(".").replace(amphipod, ""):
            continue
        if clear(position, DOORS[room]):
            depth = rooms[room].count(".")
            filled = "." * (depth - 1) + amphipod + rooms[room][depth:]
            new_hallway = hallway[:position] + "." + hallway[position + 1 :]
            steps = abs(position - DOORS[room]) + depth
            yield (
                new_hallway,
                (*rooms[:room], filled, *rooms[room + 1 :]),
            ), steps * COST[amphipod]

    # From the top of a room that still holds strangers out into the hallway.
    for room, content in enumerate(rooms):
        if not content.strip(".").replace("ABCD"[room], ""):
            continue
        depth = content.count(".")
        amphipod = content[depth]
        emptied = content[:depth] + "." + content[depth + 1 :]
        for position in range(len(hallway)):
            if position not in DOORS and clear(DOORS[room], position):
                new_hallway = hallway[:position] + amphipod + hallway[position + 1 :]
                steps = depth + 1 + abs(position - DOORS[room])
                yield (
                    new_hallway,
                    (*rooms[:room], emptied, *rooms[room + 1 :]),
                ), steps * COST[amphipod]


def least_energy(rooms: ParsedData) -> int:
    goal = tuple(letter * len(rooms[0]) for letter in "ABCD")
    return dijkstra(("." * 11, rooms), moves, lambda state: state[1] == goal)


def part_one(data: ParsedData):
    return least_energy(data)


def part_two(data: ParsedData):
    return least_energy(tuple(r[0] + extra + r[1] for r, extra in zip(data, UNFOLDED)))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
