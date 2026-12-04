from collections import Counter
from dataclasses import dataclass

from modules import List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Claim:
    id: int
    x: int
    y: int
    width: int
    height: int

    def squares(self) -> List[tuple[int, int]]:
        return List(range(self.x, self.x + self.width)).cartesian(
            range(self.y, self.y + self.height)
        )


ParsedData = List[Claim]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda n: Claim(*n))


def claimed(claims: ParsedData) -> Counter:
    return claims.map(Claim.squares).chain().counts()


def part_one(data: ParsedData):
    return List(claimed(data).values()).count_if(lambda count: count > 1)


def part_two(data: ParsedData):
    fabric = claimed(data)
    return data.find(lambda claim: claim.squares().all(lambda s: fabric[s] == 1)).id


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
