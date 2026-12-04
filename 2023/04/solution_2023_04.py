from modules import List, ints, lines
from modules.advent_of_code import solve

# The number of winning numbers on every card.
ParsedData = List[int]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    def matches(line: str) -> int:
        winning, mine = line.split(":")[1].split("|")
        return len(ints(winning).to_set() & ints(mine).to_set())

    return lines(data).map(matches)


def part_one(data: ParsedData):
    return data.filter(None).map(lambda n: 2 ** (n - 1)).sum()


def part_two(data: ParsedData):
    copies = [1] * len(data)
    for card, wins in data.enumerate():
        for next_card in range(card + 1, card + 1 + wins):
            copies[next_card] += copies[card]
    return sum(copies)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
