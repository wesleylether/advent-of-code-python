from modules import List, blocks, lines
from modules.advent_of_code import solve

ParsedData = tuple[frozenset[int], set[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    initial, notes = blocks(data)
    pots = frozenset(i for i, pot in enumerate(initial.split(": ")[1]) if pot == "#")
    rules = lines(notes).filter(lambda n: n.endswith("#")).map(lambda n: n[:5])
    return pots, set(rules)


def generation(rules: set[str], pots: frozenset[int]) -> frozenset[int]:
    return frozenset(
        i
        for i in range(min(pots) - 2, max(pots) + 3)
        if "".join("#" if j in pots else "." for j in range(i - 2, i + 3)) in rules
    )


def part_one(data: ParsedData, generations=20):
    pots, rules = data
    return sum(List(range(generations)).reduce(lambda p, _: generation(rules, p), pots))


def part_two(data: ParsedData, generations=50_000_000_000):
    # After a while the pattern only shifts: the sum grows by the same amount
    # every generation, so extrapolate from there.
    pots, rules = data
    sums, diffs = [sum(pots)], []
    while len(diffs) < 10 or len(set(diffs[-10:])) > 1:
        pots = generation(rules, pots)
        sums.append(sum(pots))
        diffs.append(sums[-1] - sums[-2])

    return sums[-1] + (generations - len(diffs)) * diffs[-1]


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
