from collections import deque
from dataclasses import dataclass
from itertools import count
from math import lcm

from modules import List, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Module:
    kind: str
    targets: tuple[str, ...]


ParsedData = dict[str, Module]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    modules = {}
    for line in lines(data):
        name, targets = line.split(" -> ")
        kind = name[0] if name[0] in "%&" else ""
        modules[name.lstrip("%&")] = Module(kind, tuple(targets.split(", ")))
    return modules


def presses(modules: ParsedData):
    """Yields, for every button press, all pulses (source, target, high) it sends."""
    on = {name: False for name in modules}
    memory = {name: {} for name in modules}
    for name, module in modules.items():
        for target in module.targets:
            if target in memory:
                memory[target][name] = False

    while True:
        queue, sent = deque([("button", "broadcaster", False)]), List()
        while queue:
            source, name, high = queue.popleft()
            sent.append((source, name, high))
            module = modules.get(name)
            if module is None:
                continue
            if module.kind == "%":
                if high:
                    continue
                on[name] = not on[name]
                high = on[name]
            elif module.kind == "&":
                memory[name][source] = high
                high = not all(memory[name].values())
            queue.extend((name, target, high) for target in module.targets)
        yield sent


def part_one(data: ParsedData):
    generator = presses(data)
    sent = List(range(1000)).map(lambda _: next(generator)).chain()
    high = sent.count_if(lambda pulse: pulse[2])
    return high * (len(sent) - high)


def part_two(data: ParsedData):
    # rx gets its pulse from one conjunction; that sends low once all of its
    # inputs sent high in the same press. Every input does so in a fixed cycle.
    (feeder,) = (name for name, m in data.items() if "rx" in m.targets)
    inputs = {name for name, m in data.items() if feeder in m.targets}
    first = {}
    for press, sent in zip(count(1), presses(data)):
        for source, target, high in sent:
            if target == feeder and high and source not in first:
                first[source] = press
        if first.keys() == inputs:
            return lcm(*first.values())


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
