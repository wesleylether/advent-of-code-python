import re
from collections import defaultdict
from dataclasses import dataclass

from modules import List, blocks
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Action:
    write: int
    move: int
    next_state: str


@dataclass(frozen=True)
class Blueprint:
    start: str
    steps: int
    rules: dict[tuple[str, int], Action]


ParsedData = Blueprint


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    header, *states = blocks(data)
    start = re.search(r"state (\w)", header)[1]
    steps = int(re.search(r"(\d+) steps", header)[1])
    rules = {}
    for state in states:
        name = re.search(r"In state (\w)", state)[1]
        for value, write, move, next_state in re.findall(
            r"value is (\d).*?value (\d).*?to the (\w+).*?state (\w)", state, re.S
        ):
            rules[name, int(value)] = Action(
                int(write), 1 if move == "right" else -1, next_state
            )

    return Blueprint(start, steps, rules)


def part_one(data: ParsedData):
    tape, cursor, state = defaultdict(int), 0, data.start
    for _ in range(data.steps):
        action = data.rules[state, tape[cursor]]
        tape[cursor] = action.write
        cursor += action.move
        state = action.next_state

    return List(tape.values()).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
