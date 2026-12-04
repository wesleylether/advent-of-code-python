from modules import List, lines
from modules.advent_of_code import solve

# Rounds as (opponent, me): 0 rock, 1 paper, 2 scissors.
ParsedData = List[tuple[int, int]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(lambda line: ("ABC".index(line[0]), "XYZ".index(line[2])))


def score(opponent: int, me: int) -> int:
    # (me - opponent) % 3 is 0 for a draw, 1 for a win and 2 for a loss.
    return me + 1 + 3 * ((me - opponent + 1) % 3)


def part_one(data: ParsedData):
    return data.star_map(score).sum()


def part_two(data: ParsedData):
    # The second column is the outcome: 0 lose, 1 draw, 2 win.
    return data.star_map(
        lambda opponent, outcome: score(opponent, (opponent + outcome - 1) % 3)
    ).sum()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
