from dataclasses import dataclass, field
from itertools import combinations

from modules import List, distance, ints, lines
from modules.advent_of_code import solve

Box = tuple[int, ...]
ParsedData = List[Box]


@dataclass
class Circuits:
    """Union-find over junction boxes."""

    parent: dict[Box, Box] = field(default_factory=dict)

    def find(self, box: Box) -> Box:
        root = self.parent.setdefault(box, box)
        if root != box:
            root = self.parent[box] = self.find(root)
        return root

    def connect(self, a: Box, b: Box) -> bool:
        root_a, root_b = self.find(a), self.find(b)
        self.parent[root_b] = root_a
        return root_a != root_b


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(tuple)


def closest_pairs(boxes: ParsedData) -> List[tuple[Box, Box]]:
    return List(combinations(boxes, 2)).sort(key=lambda pair: distance(*pair))


def part_one(data: ParsedData, connections):
    circuits = Circuits()
    for a, b in closest_pairs(data)[:connections]:
        circuits.connect(a, b)

    sizes = List(data.map(circuits.find).counts().values())
    return sizes.largest(3).product()


def part_two(data: ParsedData):
    circuits, remaining = Circuits(), len(data)
    for a, b in closest_pairs(data):
        remaining -= circuits.connect(a, b)
        if remaining == 1:
            return a[0] * b[0]


# Answers
# ==========================================================================
solve(part_one, parse, 1000)
solve(part_two, parse)
