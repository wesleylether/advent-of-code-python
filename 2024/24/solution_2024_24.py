import operator
from collections import deque
from itertools import count

from modules import List, blocks, lines
from modules.advent_of_code import solve

Connections = dict[str, tuple[str, str, str]]
ParsedData = tuple[dict[str, int], Connections]

GATES = {"AND": operator.and_, "OR": operator.or_, "XOR": operator.xor}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    wires, gates = blocks(data)
    return (
        lines(wires)
        .map(lambda line: line.split(": "))
        .star_map(lambda wire, value: (wire, int(value)))
        .to_dict(),
        lines(gates)
        .map(lambda line: line.replace(" -> ", " ").split())
        .star_map(lambda left, gate, right, output: (output, (left, gate, right)))
        .to_dict(),
    )


def evaluate(wires: dict[str, int], connections: Connections) -> dict[str, int]:
    values = dict(wires)
    pending = deque(connections.items())
    while pending:
        output, (left, gate, right) = pending.popleft()
        if left in values and right in values:
            values[output] = GATES[gate](values[left], values[right])
        else:
            pending.append((output, (left, gate, right)))

    return values


def wire(name: str, bit: int) -> str:
    return f"{name}{bit:02d}"


def is_gate(connections: Connections, output: str, gate: str) -> tuple[str, str] | None:
    """Inputs of `output` when it is produced by `gate`."""
    if output not in connections or connections[output][1] != gate:
        return None

    left, _, right = connections[output]
    return left, right


def is_input_gate(connections: Connections, output: str, gate: str, bit: int) -> bool:
    inputs = is_gate(connections, output, gate)
    return inputs is not None and sorted(inputs) == [wire("x", bit), wire("y", bit)]


def either_order(inputs, check_a, check_b) -> bool:
    a, b = inputs
    return (check_a(a) and check_b(b)) or (check_a(b) and check_b(a))


def is_sum_bit(connections: Connections, output: str, bit: int) -> bool:
    if bit == 0:
        return is_input_gate(connections, output, "XOR", 0)

    inputs = is_gate(connections, output, "XOR")
    return inputs is not None and either_order(
        inputs,
        lambda w: is_input_gate(connections, w, "XOR", bit),
        lambda w: is_carry_bit(connections, w, bit),
    )


def is_carry_bit(connections: Connections, output: str, bit: int) -> bool:
    if bit == 1:
        return is_input_gate(connections, output, "AND", 0)

    inputs = is_gate(connections, output, "OR")
    return inputs is not None and either_order(
        inputs,
        lambda w: is_input_gate(connections, w, "AND", bit - 1),
        lambda w: is_recarry(connections, w, bit - 1),
    )


def is_recarry(connections: Connections, output: str, bit: int) -> bool:
    inputs = is_gate(connections, output, "AND")
    return inputs is not None and either_order(
        inputs,
        lambda w: is_input_gate(connections, w, "XOR", bit),
        lambda w: is_carry_bit(connections, w, bit),
    )


def correct_bits(connections: Connections) -> int:
    """Number of output bits (from z00 up) that form a correct ripple-carry adder."""
    return next(
        bit for bit in count() if not is_sum_bit(connections, wire("z", bit), bit)
    )


def swap(connections: Connections, a: str, b: str) -> Connections:
    return connections | {a: connections[b], b: connections[a]}


def find_swap(connections: Connections) -> tuple[str, str]:
    baseline = correct_bits(connections)
    return (
        List(connections)
        .combinations(2)
        .find(lambda pair: correct_bits(swap(connections, *pair)) > baseline)
    )


def part_one(data: ParsedData):
    values = evaluate(*data)
    return int(
        List(values)
        .filter(lambda w: w.startswith("z"))
        .sort(reverse=True)
        .map(values.get)
        .join(),
        2,
    )


def part_two(data: ParsedData):
    _, connections = data
    swapped = List()
    for _ in range(4):
        a, b = find_swap(connections)
        connections = swap(connections, a, b)
        swapped += [a, b]

    return swapped.sort().join(",")


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
