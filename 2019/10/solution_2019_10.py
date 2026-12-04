from math import atan2, gcd, pi

from modules import Grid, List
from modules.advent_of_code import solve

Position = tuple[int, int]
ParsedData = List[Position]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data).find_all("#")


def direction(station: Position, asteroid: Position) -> Position:
    dx, dy = asteroid[0] - station[0], asteroid[1] - station[1]
    divisor = gcd(dx, dy)
    return dx // divisor, dy // divisor


def visible(asteroids: ParsedData, station: Position) -> int:
    others = asteroids.filter(lambda asteroid: asteroid != station)
    return others.map(lambda asteroid: direction(station, asteroid)).unique().length()


def best_station(asteroids: ParsedData) -> Position:
    return asteroids.max(key=lambda station: visible(asteroids, station))


def vaporized(asteroids: ParsedData, station: Position) -> List[Position]:
    """Asteroids in the order the laser (clockwise from up) vaporizes them."""

    def angle(asteroid: Position) -> float:
        dx, dy = direction(station, asteroid)
        return atan2(dx, -dy) % (2 * pi)

    def order(asteroid: Position) -> tuple[int, float]:
        # Asteroids behind others on the same line come one rotation later each.
        same_line = asteroids.count_if(
            lambda other: other != station
            and direction(station, other) == direction(station, asteroid)
            and abs(other[0] - station[0]) + abs(other[1] - station[1])
            < abs(asteroid[0] - station[0]) + abs(asteroid[1] - station[1])
        )
        return same_line, angle(asteroid)

    return asteroids.filter(lambda asteroid: asteroid != station).sort(key=order)


def part_one(data: ParsedData):
    return visible(data, best_station(data))


def part_two(data: ParsedData):
    x, y = vaporized(data, best_station(data))[199]
    return x * 100 + y


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
