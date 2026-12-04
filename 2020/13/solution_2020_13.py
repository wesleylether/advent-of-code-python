from modules import List, lines
from modules.advent_of_code import solve

Bus = tuple[int, int]  # (offset in the list, bus id)
# The earliest departure and every bus that is in service.
ParsedData = tuple[int, List[Bus]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    earliest, buses = lines(data)
    return int(earliest), List(buses.split(",")).enumerate_map(
        lambda offset, bus: (offset, int(bus)) if bus != "x" else None
    ).filter(None)


def wait(earliest: int, bus: int) -> int:
    return -earliest % bus


def place(found: tuple[int, int], bus: Bus) -> tuple[int, int]:
    """Step through the times that fit the buses so far until this bus fits too.

    The step is the product of the ids so far, so every earlier bus keeps
    departing at its offset; afterwards this bus is part of the step.
    """
    time, step = found
    offset, bus_id = bus
    while (time + offset) % bus_id:
        time += step

    return time, step * bus_id


def part_one(data: ParsedData):
    earliest, buses = data
    bus = buses.star_map(lambda _, bus_id: bus_id).min(
        key=lambda bus_id: wait(earliest, bus_id)
    )
    return bus * wait(earliest, bus)


def part_two(data: ParsedData):
    _, buses = data
    time, _ = buses.reduce(place, (0, 1))
    return time


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
