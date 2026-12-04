from modules import List, blocks, ints, lines
from modules.advent_of_code import solve

Board = List[List[int]]
ParsedData = tuple[List[int], List[Board]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    numbers, *boards = blocks(data)
    return ints(numbers), List(boards).map(lambda board: lines(board).map(ints))


def has_won(board: Board, drawn: set[int]) -> bool:
    return (board + board.transpose()).any(lambda line: line.all(lambda n: n in drawn))


def scores(numbers: List[int], boards: List[Board]) -> List[int]:
    """Scores of the boards in the order they win."""
    result, playing = List(), boards
    for turn, number in numbers.enumerate():
        drawn = set(numbers[: turn + 1])
        winners = playing.filter(lambda board: has_won(board, drawn))
        playing = playing.filter(lambda board: board not in winners)
        result += winners.map(
            lambda board: board.chain().filter(lambda n: n not in drawn).sum() * number
        )
    return result


def part_one(data: ParsedData):
    return scores(*data).first()


def part_two(data: ParsedData):
    return scores(*data).last()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
