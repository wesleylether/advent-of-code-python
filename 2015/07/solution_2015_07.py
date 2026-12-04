import operator

from modules import lines
from modules.advent_of_code import solve

ParsedData = dict[str, list[str]]

GATES = {
    "AND": operator.and_,
    "OR": operator.or_,
    "LSHIFT": operator.lshift,
    "RSHIFT": operator.rshift,
}


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .map(lambda line: line.split(" -> "))
        .star_map(lambda signal, wire: (wire, signal.split()))
        .to_dict()
    )


def signal(wire: str, circuit: ParsedData, signals: dict[str, int]) -> int:
    if wire.isdigit():
        return int(wire)

    if wire not in signals:
        match circuit[wire]:
            case [source]:
                signals[wire] = signal(source, circuit, signals)
            case ["NOT", source]:
                signals[wire] = ~signal(source, circuit, signals) & 0xFFFF
            case [left, gate, right]:
                signals[wire] = GATES[gate](
                    signal(left, circuit, signals), signal(right, circuit, signals)
                )

    return signals[wire]


def part_one(data: ParsedData):
    return signal("a", data, {})


def part_two(data: ParsedData):
    return signal("a", data, {"b": part_one(data)})


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
