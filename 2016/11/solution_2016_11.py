import re
from itertools import combinations

from modules import List, lines, shortest_distance
from modules.advent_of_code import solve

Pairs = tuple[tuple[int, int], ...]
State = tuple[int, Pairs]
ParsedData = Pairs

TOP = 3


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    floors = (
        lines(data)
        .enumerate_map(
            lambda floor, line: List(
                re.findall(r"(\w+)(?:-compatible)? (generator|microchip)", line)
            ).map(lambda item: (item, floor))
        )
        .chain()
        .to_dict()
    )
    return tuple(
        sorted(
            (floor, floors[(element, "microchip")])
            for (element, kind), floor in floors.items()
            if kind == "generator"
        )
    )


def is_safe(pairs: Pairs) -> bool:
    generators = {generator for generator, _ in pairs}
    return all(chip == generator or chip not in generators for generator, chip in pairs)


def moves(state: State) -> List[State]:
    elevator, pairs = state
    items = [floor for pair in pairs for floor in pair]
    here = [index for index, floor in enumerate(items) if floor == elevator]
    lowest = min(items)
    targets = [f for f in (elevator - 1, elevator + 1) if lowest <= f <= TOP]

    def move(target: int, carried: tuple[int, ...]) -> State:
        moved = [
            target if index in carried else floor for index, floor in enumerate(items)
        ]
        return target, tuple(sorted(zip(moved[::2], moved[1::2])))

    return List(
        move(target, carried)
        for target in targets
        for carried in [*combinations(here, 1), *combinations(here, 2)]
    ).filter(lambda next_state: is_safe(next_state[1]))


def fewest_steps(pairs: Pairs) -> int | None:
    return shortest_distance(
        (0, pairs),
        moves,
        lambda state: all(floor == TOP for pair in state[1] for floor in pair),
    )


def part_one(data: ParsedData):
    return fewest_steps(data)


def part_two(data: ParsedData):
    return fewest_steps(tuple(sorted(data + ((0, 0), (0, 0)))))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
