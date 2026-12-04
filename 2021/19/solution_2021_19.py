from collections import Counter
from itertools import permutations, product

from modules import List, blocks, ints, lines, manhattan
from modules.advent_of_code import solve

Point = tuple[int, int, int]
ParsedData = List[List[Point]]


def rotations() -> List:
    """The 24 rotations: axis permutations with signs that keep the handedness."""

    def parity(order) -> int:
        return sum(order[i] > order[j] for i in range(3) for j in range(i + 1, 3)) % 2

    return List(
        (order, signs)
        for order in permutations(range(3))
        for signs in product((1, -1), repeat=3)
        if (signs[0] * signs[1] * signs[2]) * (-1) ** parity(order) == 1
    )


ROTATIONS = rotations()


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return blocks(data).map(lambda block: lines(block)[1:].map(ints).map(tuple))


def rotate(point: Point, rotation) -> Point:
    order, signs = rotation
    return tuple(point[axis] * sign for axis, sign in zip(order, signs))


def fingerprint(beacons: List[Point]) -> Counter:
    """Distances between all pairs of beacons; overlapping scanners share many."""
    return beacons.combinations(2).star_map(manhattan).counts()


def align(known: List[Point], beacons: List[Point]) -> tuple[List[Point], Point] | None:
    """`beacons` moved into the frame of `known` and the scanner position, if 12 match."""
    for rotation in ROTATIONS:
        rotated = beacons.map(lambda point: rotate(point, rotation))
        offsets = Counter(
            tuple(k - r for k, r in zip(a, b)) for a in known for b in rotated
        )
        offset, matches = offsets.most_common(1)[0]
        if matches >= 12:
            moved = rotated.map(lambda p: tuple(c + o for c, o in zip(p, offset)))
            return moved, offset
    return None


def locate(scanners: ParsedData) -> tuple[set[Point], List[Point]]:
    """All beacons and all scanner positions, relative to scanner 0."""
    prints = scanners.map(fingerprint)
    aligned, positions, queue = {0: scanners[0]}, {0: (0, 0, 0)}, [0]
    while queue:
        base = queue.pop()
        for index, beacons in scanners.enumerate():
            if index in aligned or sum((prints[base] & prints[index]).values()) < 66:
                continue
            if result := align(aligned[base], beacons):
                aligned[index], positions[index] = result
                queue.append(index)

    return set(List(aligned.values()).chain()), List(positions.values())


def part_one(data: ParsedData):
    return len(locate(data)[0])


def part_two(data: ParsedData):
    return locate(data)[1].combinations(2).star_map(manhattan).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
