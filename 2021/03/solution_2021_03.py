from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[str]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data)


def most_common_bit(numbers: ParsedData, position: int) -> str:
    ones = numbers.count_if(lambda n: n[position] == "1")
    return "1" if ones * 2 >= len(numbers) else "0"


def rating(numbers: ParsedData, keep_most_common: bool) -> int:
    position = 0
    while len(numbers) > 1:
        common = most_common_bit(numbers, position)
        numbers = numbers.filter(lambda n: (n[position] == common) == keep_most_common)
        position += 1
    return int(numbers[0], 2)


def part_one(data: ParsedData):
    gamma = List(range(len(data[0]))).map(lambda i: most_common_bit(data, i)).join()
    epsilon = gamma.translate(str.maketrans("01", "10"))
    return int(gamma, 2) * int(epsilon, 2)


def part_two(data: ParsedData):
    return rating(data, True) * rating(data, False)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
