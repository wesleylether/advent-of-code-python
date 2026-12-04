from dataclasses import dataclass

from modules import List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Blueprint:
    id: int
    # Per robot (ore, clay, obsidian, geode) its cost in (ore, clay, obsidian).
    costs: tuple[tuple[int, int, int], ...]

    def most_geodes(self, minutes: int) -> int:
        # Never build more robots of a kind than any robot needs per minute.
        limits = [max(cost[kind] for cost in self.costs) for kind in range(3)]
        best = 0

        def search(time: int, robots: tuple, stock: tuple, geodes: int):
            nonlocal best
            best = max(best, geodes)
            # Even a new geode robot every minute would not beat the best.
            if geodes + time * (time - 1) // 2 <= best:
                return
            for kind in (3, 2, 1, 0):
                if kind < 3 and robots[kind] >= limits[kind]:
                    continue
                cost = self.costs[kind]
                # Wait until the robot can be built, then build it.
                if any(c > 0 and robots[r] == 0 for r, c in enumerate(cost)):
                    continue
                wait = max(
                    (-(-(c - stock[r]) // robots[r]) if c > stock[r] else 0)
                    for r, c in enumerate(cost)
                )
                left = time - wait - 1
                if left <= 0:
                    continue
                new_stock = tuple(
                    stock[r] + robots[r] * (wait + 1) - cost[r] for r in range(3)
                )
                if kind == 3:
                    search(left, robots, new_stock, geodes + left)
                else:
                    more = tuple(n + (r == kind) for r, n in enumerate(robots))
                    search(left, more, new_stock, geodes)

        search(minutes, (1, 0, 0), (0, 0, 0), 0)
        return best


ParsedData = List[Blueprint]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def blueprint(n: List[int]) -> Blueprint:
        return Blueprint(
            n[0], ((n[1], 0, 0), (n[2], 0, 0), (n[3], n[4], 0), (n[5], 0, n[6]))
        )

    return lines(data).map(ints).map(blueprint)


def part_one(data: ParsedData):
    return data.map(lambda b: b.id * b.most_geodes(24)).sum()


def part_two(data: ParsedData):
    return data[:3].map(lambda b: b.most_geodes(32)).product()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
