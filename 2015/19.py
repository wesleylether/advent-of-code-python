import random

from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = tuple[str, List[tuple[str, str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    replacements, molecule = blocks(data)
    return molecule.strip(), lines(replacements).map(lambda l: tuple(l.split(" => ")))


def replace_once(molecule: str, source: str, target: str) -> set[str]:
    return {
        molecule[:i] + target + molecule[i + len(source) :]
        for i in range(len(molecule))
        if molecule.startswith(source, i)
    }


def part_one(data: ParsedData):
    molecule, replacements = data
    return len(
        set().union(*replacements.star_map(lambda s, t: replace_once(molecule, s, t)))
    )


def part_two(data: ParsedData):
    molecule, replacements = data
    reductions = replacements.star_map(lambda source, target: (target, source))

    while True:
        random.shuffle(reductions)
        target, steps = molecule, 0
        while target != "e":
            reduction = reductions.find(lambda r: r[0] in target)
            if reduction is None:
                break
            target = target.replace(*reduction, 1)
            steps += 1
        else:
            return steps


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
