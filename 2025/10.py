import heapq
import re
import time
from collections import defaultdict, Counter, deque
from copy import deepcopy
from math import gcd

from modules.advent_of_code import solve, dd, ddd, pp
from modules import Grid, List

ParsedData = List[dict[str, List[str | int]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    d = List()
    for line in data.splitlines():
        matches = re.match(r"\[(.+)\]\s(.+)\s\{(.+)\}", line)
        lights = List(l for l in matches[1])
        buttons = List(
            List(map(int, re.findall(r"\d+", n))) for n in matches[2].split()
        )
        joltage = List(map(int, re.findall(r"\d+", matches[3])))
        d.append(
            {
                "lights": lights,
                "buttons": buttons,
                "joltage": joltage,
            }
        )
    return d


def find_min_operators(start_list, target_list, operators):
    start_state = tuple(start_list)
    target_state = tuple(target_list)

    if start_state == target_state:
        return 0

    queue = deque([start_state])
    distance = {start_state: 0}
    path = {start_state: None}

    def apply_operator(state, op):
        new_list = list(state)
        for index in op:
            new_list[index] = "#" if new_list[index] == "." else "."
        return tuple(new_list)

    while queue:
        current_state = queue.popleft()

        for op in operators:
            next_state = apply_operator(current_state, op)

            if next_state not in distance:
                distance[next_state] = distance[current_state] + 1
                path[next_state] = (
                    current_state,
                    op,
                )

                if next_state == target_state:
                    min_steps = distance[target_state]

                    sequence = []
                    temp_state = target_state
                    while path[temp_state] is not None:
                        parent_state, operator_used = path[temp_state]
                        sequence.append(operator_used)
                        temp_state = parent_state

                    sequence.reverse()

                    return min_steps

                queue.append(next_state)

    return 0


def part_one(data: ParsedData):
    count = 0
    for d in data:
        count += find_min_operators(
            ["." for _ in range(len(d["lights"]))], d["lights"], d["buttons"]
        )

    return count


def find_min_additive_operators(start_list, target_list, index_operators):
    start_state = tuple(start_list)
    target_state = tuple(target_list)
    N = len(target_list)

    if start_state == target_state:
        return 0

    queue = deque([start_state])
    distance = {start_state: 0}
    path = {start_state: None}

    def apply_operator_add_by_index(state, operator_indices):
        new_list = list(state)

        for index in operator_indices:
            if 0 <= index < N:
                new_list[index] += 1
            else:
                raise IndexError(
                    f"Operator {operator_indices} bevat ongeldige index {index} voor array van lengte {N}"
                )

        return tuple(new_list)

    while queue:
        current_state = queue.popleft()

        for op_indices in index_operators:
            try:
                next_state = apply_operator_add_by_index(current_state, op_indices)
            except IndexError as e:
                print(f"Fout: {e}")
                continue

            if any(next_state[i] > target_state[i] for i in range(N)):
                continue

            if next_state in distance:
                continue

            new_distance = distance[current_state] + 1

            distance[next_state] = new_distance
            path[next_state] = (current_state, op_indices)

            if next_state == target_state:
                min_steps = new_distance

                sequence = []
                temp_state = next_state
                while path[temp_state] is not None:
                    _, operator_used = path[temp_state]
                    sequence.append(operator_used)
                    temp_state = path[temp_state][0]

                sequence.reverse()

                operator_counts = {}
                for op in index_operators:
                    count = sequence.count(tuple(op))
                    if count > 0:
                        operator_counts[tuple(op)] = count

                return min_steps

            queue.append(next_state)

    return 0


def part_two(data):
    count = 0
    for d in data:
        count += find_min_additive_operators(
            [0 for _ in range(len(d["joltage"]))], d["joltage"], d["buttons"]
        )

    return count


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
