from dataclasses import dataclass
from itertools import count

from modules import List, ints
from modules.advent_of_code import solve


@dataclass
class Sleigh:
    packages: List[int]

    def groups_of(self, packages: List[int], size: int, target: int) -> List[List[int]]:
        return packages.combinations(size).filter(lambda group: group.sum() == target)

    def can_split(self, packages: List[int], groups: int, target: int) -> bool:
        if groups == 1:
            return packages.sum() == target

        return List(range(1, packages.length())).any(
            lambda size: self.groups_of(packages, size, target).any(
                lambda group: self.can_split(
                    packages.filter(lambda p: p not in group), groups - 1, target
                )
            )
        )

    def balance(self, groups: int) -> int:
        target = self.packages.sum() // groups

        for size in count(1):
            first = (
                self.groups_of(self.packages, size, target)
                .sort(key=lambda group: group.product())
                .find(
                    lambda group: self.can_split(
                        self.packages.filter(lambda p: p not in group),
                        groups - 1,
                        target,
                    )
                )
            )
            if first is not None:
                return first.product()


ParsedData = Sleigh


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Sleigh(ints(data).sort(reverse=True))


def part_one(data: ParsedData):
    return data.balance(3)


def part_two(data: ParsedData):
    return data.balance(4)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
