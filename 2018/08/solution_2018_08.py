from dataclasses import dataclass

from modules import List, ints
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Node:
    children: List["Node"]
    metadata: List[int]

    def checksum(self) -> int:
        return self.metadata.sum() + self.children.map(Node.checksum).sum()

    def value(self) -> int:
        if not self.children:
            return self.metadata.sum()

        return (
            self.metadata.filter(lambda i: 1 <= i <= len(self.children))
            .map(lambda i: self.children[i - 1].value())
            .sum()
        )


ParsedData = Node


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    numbers = iter(ints(data))

    def node() -> Node:
        children, metadata = next(numbers), next(numbers)
        return Node(
            List(range(children)).map(lambda _: node()),
            List(range(metadata)).map(lambda _: next(numbers)),
        )

    return node()


def part_one(data: ParsedData):
    return data.checksum()


def part_two(data: ParsedData):
    return data.value()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
