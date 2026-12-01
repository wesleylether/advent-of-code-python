import heapq
import re
import time
from collections import defaultdict, Counter, deque
from copy import deepcopy
from math import gcd

from modules.advent_of_code import solve, dd, ddd, pp
from modules import Grid, List
from modules.enums import Rotation, Flip


# Start coding here
# ==========================================================================
def parse(data):
    shapes = {}
    regions = List()
    for d in data.split("\n\n"):
        s = set()
        lines = d.splitlines()
        if re.match(r"\d:", lines[0]):
            index = int(re.match(r"(\d):", lines[0]).group(1))
            initial_shape = List(
                tuple(1 if ll == "#" else 0 for ll in l) for l in lines[1:]
            )
            initial_shape = List([(0, 1, 1), (0, 0, 0), (0, 0, 0)])
            pp(initial_shape)
            pp(initial_shape.flip(Flip.Horizontal))
            pp(initial_shape.flip(Flip.Vertical))

            dd("")
        else:
            for region in lines:
                size, shapes = region.split(": ")
                x, y = map(int, size.split("x"))
                regions.append(((x, y), List(map(int, shapes.split()))))
    return shapes, regions


def part_one(data):
    count = 0
    dd(data)

    return count


def part_two(data):
    count = 0
    dd(data)

    return count


# Answers
# ==========================================================================
solve(part_one, parse)
# solve(part_two, parse)
