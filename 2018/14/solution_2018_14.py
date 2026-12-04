from modules import digits
from modules.advent_of_code import solve

ParsedData = str


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def scoreboard(until) -> bytearray:
    """Make recipes until `until(scores)` holds."""
    scores, first, second = bytearray([3, 7]), 0, 1
    while not until(scores):
        total = scores[first] + scores[second]
        scores.extend(divmod(total, 10) if total >= 10 else (total,))
        first = (first + 1 + scores[first]) % len(scores)
        second = (second + 1 + scores[second]) % len(scores)

    return scores


def part_one(data: ParsedData):
    recipes = int(data)
    scores = scoreboard(lambda scores: len(scores) >= recipes + 10)
    return "".join(map(str, scores[recipes : recipes + 10]))


def part_two(data: ParsedData):
    target = bytes(digits(data))
    return scoreboard(lambda scores: target in scores[-len(target) - 1 :]).index(target)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
