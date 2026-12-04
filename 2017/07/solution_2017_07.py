from dataclasses import dataclass
from functools import cache

from modules import List, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Program:
    name: str
    weight: int
    children: tuple[str, ...]


ParsedData = dict[str, Program]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def program(line: str) -> Program:
        name, weight, *children = line.replace(",", "").replace("->", "").split()
        return Program(name, int(weight[1:-1]), tuple(children))

    return lines(data).map(program).map(lambda p: (p.name, p)).to_dict()


def bottom(tower: ParsedData) -> str:
    children = List(tower.values()).map(lambda p: p.children).chain().to_set()
    return List(tower).find(lambda name: name not in children)


def part_one(data: ParsedData):
    return bottom(data)


def part_two(data: ParsedData):
    @cache
    def total(name: str) -> int:
        return data[name].weight + List(data[name].children).map(total).sum()

    def correction(name: str) -> int | None:
        children = List(data[name].children)
        totals = children.map(total)
        if len(totals.unique()) <= 1:
            return None

        common, odd = totals.most_common()
        wrong = children[totals.index(odd)]
        return correction(wrong) or data[wrong].weight + common - odd

    return correction(bottom(data))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
