import re
from dataclasses import dataclass
from functools import cache

from modules import List, ints
from modules.advent_of_code import solve

Counters = tuple[int, ...]


@dataclass(frozen=True)
class Machine:
    lights: Counters
    buttons: tuple[Counters, ...]
    joltage: Counters

    def effect(self, presses: List[Counters]) -> Counters:
        """How much each counter goes up when every button in `presses` is pressed once."""
        return tuple(
            presses.count_if(lambda button: counter in button)
            for counter in range(len(self.joltage))
        )


ParsedData = List[Machine]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    pattern = r"\[(.+)\]\s(.+)\s\{(.+)\}"
    return List(re.findall(pattern, data)).star_map(
        lambda lights, buttons, joltage: Machine(
            lights=tuple(int(light == "#") for light in lights),
            buttons=tuple(tuple(ints(button)) for button in buttons.split()),
            joltage=tuple(ints(joltage)),
        )
    )


def button_combinations(machine: Machine) -> dict[Counters, List[tuple[Counters, int]]]:
    """Every combination of buttons pressed at most once, grouped by parity of its effect."""
    buttons = List(machine.buttons)
    return (
        List(range(len(buttons) + 1))
        .map(buttons.combinations)
        .chain()
        .map(lambda presses: (machine.effect(presses), len(presses)))
        .group_by(lambda option: tuple(counter % 2 for counter in option[0]))
    )


def fewest_presses_lights(machine: Machine) -> int:
    return button_combinations(machine)[machine.lights].star_map(lambda _, n: n).min()


def fewest_presses_joltage(machine: Machine) -> int | float:
    """Any solution is `once + 2 * rest` with `once` pressing buttons at most once."""
    options = button_combinations(machine)

    @cache
    def fewest(joltage: Counters) -> int | float:
        if not any(joltage):
            return 0

        parity = tuple(counter % 2 for counter in joltage)
        return min(
            (
                presses
                + 2 * fewest(tuple((j - e) // 2 for j, e in zip(joltage, effect)))
                for effect, presses in options.get(parity, [])
                if all(e <= j for e, j in zip(effect, joltage))
            ),
            default=float("inf"),
        )

    return fewest(machine.joltage)


def part_one(data: ParsedData):
    return data.map(fewest_presses_lights).sum()


def part_two(data: ParsedData):
    return data.map(fewest_presses_joltage).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
