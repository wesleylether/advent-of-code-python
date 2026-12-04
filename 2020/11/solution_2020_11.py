from modules import Direction, Grid, find_cycle
from modules.advent_of_code import solve

FLOOR = "."

Position = tuple[int, int]
ParsedData = Grid


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def seat_in_view(area: Grid, seat: Position, direction: Direction, nearby: bool):
    """The adjacent seat, or (not `nearby`) the first seat in that direction."""
    position = direction.move(seat)
    while not nearby and area.get(position) == FLOOR:
        position = direction.move(position)

    return position if area.get(position, FLOOR) != FLOOR else None


def seats_in_view(area: Grid, nearby: bool) -> dict[Position, list[Position]]:
    return {
        seat: [
            other
            for direction in Direction
            if (other := seat_in_view(area, seat, direction, nearby)) is not None
        ]
        for value, seat in area
        if value != FLOOR
    }


def stable_occupied(area: Grid, nearby: bool, tolerance: int) -> int:
    """Occupied seats once the seating stops changing (it starts empty)."""
    in_view = seats_in_view(area, nearby)

    def step(occupied: frozenset[Position]) -> frozenset[Position]:
        return frozenset(
            seat
            for seat, others in in_view.items()
            if (taken := sum(other in occupied for other in others)) == 0
            or (seat in occupied and taken < tolerance)
        )

    # A stable seating is a cycle of one step: it starts where the cycle starts.
    offset, _, states = find_cycle(frozenset(), step)
    return len(states[offset])


def part_one(data: ParsedData):
    return stable_occupied(data, nearby=True, tolerance=4)


def part_two(data: ParsedData):
    return stable_occupied(data, nearby=False, tolerance=5)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
