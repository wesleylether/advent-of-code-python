import re

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[tuple]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(
        lambda line: (
            " ".join(line.split()[:2]),
            *(
                int(argument) if argument.isdigit() else argument
                for argument in re.findall(r"\b(\w)\b", line)
            ),
        )
    )


def rotate(password: str, steps: int) -> str:
    steps %= len(password)
    return password[-steps:] + password[:-steps] if steps else password


def scramble(password: str, operation: tuple) -> str:
    match operation:
        case ("swap position", x, y):
            return List(password).swap_items(x, y).join()
        case ("swap letter", a, b):
            return password.translate(str.maketrans(a + b, b + a))
        case ("rotate left", steps):
            return rotate(password, -steps)
        case ("rotate right", steps):
            return rotate(password, steps)
        case ("rotate based", letter):
            index = password.index(letter)
            return rotate(password, 1 + index + (index >= 4))
        case ("reverse positions", x, y):
            return password[:x] + password[x : y + 1][::-1] + password[y + 1 :]
        case ("move position", x, y):
            letters = List(password)
            letters.insert(y, letters.pop(x))
            return letters.join()


def unscramble(password: str, operation: tuple) -> str:
    match operation:
        case ("rotate left", steps):
            return rotate(password, steps)
        case ("rotate right", steps):
            return rotate(password, -steps)
        case ("rotate based", _):
            return (
                List(range(len(password)))
                .map(lambda steps: rotate(password, -steps))
                .find(lambda before: scramble(before, operation) == password)
            )
        case ("move position", x, y):
            return scramble(password, ("move position", y, x))
        case _:
            return scramble(password, operation)


def part_one(data: ParsedData, password):
    return data.reduce(scramble, password)


def part_two(data: ParsedData, scrambled):
    return data.reverse().reduce(unscramble, scrambled)


# Answers
# ==========================================================================
solve(part_one, parse, "abcdefgh")
solve(part_two, parse, "fbgdceah")
