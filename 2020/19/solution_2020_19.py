from modules import List, blocks, lines
from modules.advent_of_code import solve

# Every rule number with a letter or its alternatives (lists of rule numbers).
Rules = dict[str, str | list[list[str]]]
ParsedData = tuple[Rules, List[str]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    rules_block, messages = blocks(data)
    rules = {}
    for line in lines(rules_block):
        number, rule = line.split(": ")
        rules[number] = (
            rule.strip('"')
            if rule.startswith('"')
            else [o.split() for o in rule.split(" | ")]
        )

    return rules, lines(messages)


def ends(rules: Rules, rule: str, message: str, start: int) -> set[int]:
    """Every position where a match of `rule` from `start` can end (loops are fine)."""
    if isinstance(rules[rule], str):
        return {start + 1} if message[start : start + 1] == rules[rule] else set()

    found = set()
    for sequence in rules[rule]:
        positions = {start}
        for part in sequence:
            positions = {
                end for p in positions for end in ends(rules, part, message, p)
            }
        found |= positions
    return found


def matching(rules: Rules, messages: List[str]) -> int:
    return messages.count_if(lambda m: len(m) in ends(rules, "0", m, 0))


def part_one(data: ParsedData):
    return matching(*data)


def part_two(data: ParsedData):
    rules, messages = data
    looping = {
        **rules,
        "8": [["42"], ["42", "8"]],
        "11": [["42", "31"], ["42", "11", "31"]],
    }
    return matching(looping, messages)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
