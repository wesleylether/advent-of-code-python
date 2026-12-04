import re

from modules import List, ints
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}
# Items that end the game (or never let it continue).
DANGEROUS = {
    "infinite loop",
    "giant electromagnet",
    "molten lava",
    "photons",
    "escape pod",
}

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def room(output: str) -> tuple[str, List[str], List[str]]:
    """Name, doors and items of the (last) room in the output."""
    name = re.findall(r"== (.+) ==", output)[-1]
    description = output[output.rindex("==") :]

    def listed(title: str) -> List[str]:
        section = re.search(title + r":\n((?:- .+\n)+)", description)
        return List(re.findall(r"- (.+)", section[1])) if section else List()

    return name, listed("Doors here lead"), listed("Items here")


def explore(droid: Intcode):
    """Walk every room; returns the route to each safe item and to the pressure floor."""
    items, seen, checkpoint = {}, set(), None

    def visit(droid: Intcode, output: str, route: tuple[str, ...]):
        nonlocal checkpoint
        name, doors, here = room(output)
        if name in seen:
            return
        seen.add(name)
        for item in here.filter(lambda item: item not in DANGEROUS):
            items[item] = route
        for door in doors:
            moved = droid.copy()
            result = moved.ascii(door + "\n")
            if "Alert!" in result:
                checkpoint = (*route, door)
            elif not route or door != OPPOSITE[route[-1]]:
                visit(moved, result, (*route, door))

    visit(droid, droid.ascii(), ())
    return items, checkpoint


def part_one(data: ParsedData):
    droid = data.copy()
    items, checkpoint = explore(droid.copy())
    droid.ascii()
    for item, route in items.items():
        back = [OPPOSITE[door] for door in reversed(route)]
        droid.ascii("".join(f"{step}\n" for step in [*route, f"take {item}", *back]))
    droid.ascii("".join(f"{step}\n" for step in checkpoint[:-1]))

    # Try every combination of items on the pressure-sensitive floor.
    for size in range(len(items) + 1):
        for carried in List(items).combinations(size):
            attempt = droid.copy()
            attempt.ascii(
                "".join(f"drop {item}\n" for item in items if item not in carried)
            )
            result = attempt.ascii(checkpoint[-1] + "\n")
            if "Alert!" not in result:
                return ints(result).last()


# Answers
# ==========================================================================
solve(part_one, parse)
