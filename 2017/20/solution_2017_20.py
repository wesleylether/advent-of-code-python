from dataclasses import dataclass

from modules import List, ints, lines, manhattan
from modules.advent_of_code import solve

Vector = tuple[int, int, int]


@dataclass(frozen=True)
class Particle:
    position: Vector
    velocity: Vector
    acceleration: Vector

    def tick(self) -> "Particle":
        velocity = add(self.velocity, self.acceleration)
        return Particle(add(self.position, velocity), velocity, self.acceleration)


ParsedData = List[Particle]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .map(ints)
        .map(lambda n: Particle(tuple(n[0:3]), tuple(n[3:6]), tuple(n[6:9])))
    )


def add(a: Vector, b: Vector) -> Vector:
    return a[0] + b[0], a[1] + b[1], a[2] + b[2]


def without_collisions(particles: ParsedData) -> ParsedData:
    positions = particles.map(lambda p: p.position).counts()
    return particles.filter(lambda p: positions[p.position] == 1)


def part_one(data: ParsedData):
    # In the long run the smallest acceleration (then velocity, position) stays closest.
    return data.index(
        data.min(
            key=lambda p: (
                manhattan(p.acceleration, (0, 0, 0)),
                manhattan(p.velocity, (0, 0, 0)),
                manhattan(p.position, (0, 0, 0)),
            )
        )
    )


def part_two(data: ParsedData, ticks=1000):
    return (
        List(range(ticks))
        .reduce(
            lambda particles, _: without_collisions(particles.map(Particle.tick)), data
        )
        .length()
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
