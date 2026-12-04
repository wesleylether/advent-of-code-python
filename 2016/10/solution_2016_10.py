import re
from collections import defaultdict, deque
from dataclasses import dataclass

from modules import List, ints, lines
from modules.advent_of_code import solve

Target = tuple[str, int]


@dataclass
class Factory:
    chips: List[tuple[int, Target]]
    rules: dict[Target, tuple[Target, Target]]


ParsedData = Factory


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    instructions = lines(data)
    return Factory(
        instructions.filter(lambda line: line.startswith("value")).map(parse_chip),
        instructions.filter(lambda line: line.startswith("bot"))
        .map(parse_rule)
        .to_dict(),
    )


def parse_chip(line: str) -> tuple[int, Target]:
    value, bot = ints(line)
    return value, ("bot", bot)


def parse_rule(line: str) -> tuple[Target, tuple[Target, Target]]:
    bot, low, high = re.findall(r"(bot|output) (\d+)", line)
    return target(*bot), (target(*low), target(*high))


def target(kind: str, number: str) -> Target:
    return kind, int(number)


def run(factory: Factory) -> tuple[dict[int, tuple[int, int]], dict[int, int]]:
    holding = defaultdict(list)
    for chip, bot in factory.chips:
        holding[bot].append(chip)

    compared = {}
    ready = deque(bot for bot, chips in holding.items() if len(chips) == 2)
    while ready:
        bot = ready.popleft()
        low, high = sorted(holding.pop(bot))
        compared[bot[1]] = (low, high)
        for target, chip in zip(factory.rules[bot], (low, high)):
            holding[target].append(chip)
            if target[0] == "bot" and len(holding[target]) == 2:
                ready.append(target)

    outputs = {
        number: chips[0]
        for (kind, number), chips in holding.items()
        if kind == "output"
    }
    return compared, outputs


def part_one(data: ParsedData, chips):
    compared, _ = run(data)
    return List(compared.items()).find(lambda item: item[1] == tuple(sorted(chips)))[0]


def part_two(data: ParsedData):
    _, outputs = run(data)
    return List([0, 1, 2]).map(outputs.get).product()


# Answers
# ==========================================================================
solve(part_one, parse, [61, 17])
solve(part_two, parse)
