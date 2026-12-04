from dataclasses import dataclass

from modules import Grid, List, ints, lines
from modules.advent_of_code import solve


@dataclass(frozen=True)
class Light:
    x: int
    y: int
    dx: int
    dy: int

    def at(self, second: int) -> tuple[int, int]:
        return self.x + self.dx * second, self.y + self.dy * second


ParsedData = List[Light]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return lines(data).map(ints).map(lambda n: Light(*n))


def height(lights: ParsedData, second: int) -> int:
    ys = lights.map(lambda light: light.at(second)[1])
    return ys.max() - ys.min()


def message_second(lights: ParsedData) -> int:
    """The message appears when the lights are closest together."""
    second = 0
    while height(lights, second + 1) < height(lights, second):
        second += 1
    return second


def part_one(data: ParsedData):
    second = message_second(data)
    return f"\n{Grid.from_points(data.map(lambda light: light.at(second)))}"


def part_two(data: ParsedData):
    return message_second(data)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
