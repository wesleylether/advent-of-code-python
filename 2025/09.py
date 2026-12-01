import re
from functools import lru_cache

from modules.advent_of_code import solve
from modules.data_structures.list import List

ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    # Parse lines like "x,y" into List[(x, y)] preserving order (polygon path uses input order)
    return List(
        (int(m[1]), int(m[2]))
        for m in (
            re.match(r"\s*(-?\d+)\s*,\s*(-?\d+)\s*", line) for line in data.splitlines()
        )
        if m
    )


def part_one(data: ParsedData):
    # Number of unit squares in the closed axis-aligned rectangle between two points
    # equals (|dx| + 1) * (|dy| + 1). Skip degenerate rectangles where dx == 0 or dy == 0.
    best = 0
    for (x1, y1) in data:
        for (x2, y2) in data:
            dx = abs(x1 - x2)
            dy = abs(y1 - y2)
            if dx == 0 or dy == 0:
                continue
            size = (dx + 1) * (dy + 1)
            if size > best:
                best = size

    return best


def part_two(data: ParsedData):
    # Build orthogonal polygon from the red tiles in input order (wrapping)
    if len(data) < 2:
        return 0

    points = list(data)
    edges = []  # list of ((x1,y1),(x2,y2))
    for i in range(len(points)):
        a = points[i]
        b = points[(i + 1) % len(points)]
        edges.append((a, b))

    @lru_cache(maxsize=None)
    def on_edge(px: int, py: int) -> bool:
        for (a, b) in edges:
            (x1, y1), (x2, y2) = a, b
            if x1 == x2 == px and min(y1, y2) <= py <= max(y1, y2):
                return True
            if y1 == y2 == py and min(x1, x2) <= px <= max(x1, x2):
                return True
        return False

    @lru_cache(maxsize=None)
    def inside_or_on(px: int, py: int) -> bool:
        # Boundary is inside
        if on_edge(px, py):
            return True

        # Ray casting to the right; ignore horizontal edges for crossings
        inside = False
        for (a, b) in edges:
            (x1, y1), (x2, y2) = a, b
            # Skip horizontal edges for crossing count
            if y1 == y2:
                continue
            # Ensure y1 < y2
            if y1 > y2:
                x1, x2 = x2, x1
                y1, y2 = y2, y1

            # Check if the vertical span straddles py (using half-open (y1, y2])
            if py <= y1 or py > y2:
                continue

            # x-coordinate of intersection of the edge with the horizontal ray at y=py
            # Since edges are vertical or horizontal in this puzzle, x1 == x2 for vertical edges
            if x1 == x2:
                x_intersect = x1
            else:
                # diagonal shouldn't occur, but keep general formula
                x_intersect = x1 + (x2 - x1) * (py - y1) / (y2 - y1)

            if x_intersect > px:
                inside = not inside

        return inside

    # Helper to validate that a whole horizontal/vertical side lies within the polygon (tiles wise)
    def horizontal_inside(y: int, x_lo: int, x_hi: int) -> bool:
        if x_lo > x_hi:
            x_lo, x_hi = x_hi, x_lo
        for x in range(x_lo, x_hi + 1):
            if not inside_or_on(x, y):
                return False
        return True

    def vertical_inside(x: int, y_lo: int, y_hi: int) -> bool:
        if y_lo > y_hi:
            y_lo, y_hi = y_hi, y_lo
        for y in range(y_lo, y_hi + 1):
            if not inside_or_on(x, y):
                return False
        return True

    reds = set(points)
    best = 0
    for (x1, y1) in reds:
        for (x2, y2) in reds:
            if x1 == x2 or y1 == y2:
                continue  # need opposite corners
            # Rectangle bounds
            minx, maxx = (x1, x2) if x1 <= x2 else (x2, x1)
            miny, maxy = (y1, y2) if y1 <= y2 else (y2, y1)

            # Validate perimeter is inside first (cheap prune)
            if not horizontal_inside(miny, minx, maxx):
                continue
            if not horizontal_inside(maxy, minx, maxx):
                continue
            if not vertical_inside(minx, miny, maxy):
                continue
            if not vertical_inside(maxx, miny, maxy):
                continue

            # Ensure the entire rectangle area is inside/on the polygon (all tiles green or red)
            all_inside = True
            for yy in range(miny, maxy + 1):
                if not all_inside:
                    break
                for xx in range(minx, maxx + 1):
                    if not inside_or_on(xx, yy):
                        all_inside = False
                        break

            if not all_inside:
                continue

            area = (maxx - minx + 1) * (maxy - miny + 1)
            if area > best:
                best = area

    return best


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
