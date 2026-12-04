import heapq

from modules import Direction, Grid
from modules.advent_of_code import solve

ParsedData = Grid
State = tuple[tuple[int, int], Direction]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Grid.from_string(data)


def lowest_scores(grid: Grid, starts: list[State], backwards=False) -> dict[State, int]:
    """Dijkstra over (position, facing): a step costs 1 and a 90° turn 1000."""
    scores = {}
    queue = [(0, i, state) for i, state in enumerate(starts)]
    counter = len(queue)

    while queue:
        score, _, (position, facing) = heapq.heappop(queue)
        if (position, facing) in scores:
            continue
        scores[position, facing] = score

        step = facing.opposite() if backwards else facing
        options = [
            (score + 1, (step.move(position), facing)),
            (score + 1000, (position, facing.turn_left())),
            (score + 1000, (position, facing.turn_right())),
        ]
        for next_score, (next_position, next_facing) in options:
            if (
                grid[next_position] != "#"
                and (next_position, next_facing) not in scores
            ):
                heapq.heappush(
                    queue, (next_score, counter, (next_position, next_facing))
                )
                counter += 1

    return scores


def best_score(grid: Grid, scores: dict[State, int]) -> int:
    end = grid.search("E")
    return min(
        scores.get((end, facing), float("inf")) for facing in Direction.orthogonal()
    )


def part_one(data: ParsedData):
    forward = lowest_scores(data, [(data.search("S"), Direction.Right)])
    return best_score(data, forward)


def part_two(data: ParsedData):
    forward = lowest_scores(data, [(data.search("S"), Direction.Right)])
    end_states = [(data.search("E"), facing) for facing in Direction.orthogonal()]
    backward = lowest_scores(data, end_states, backwards=True)
    best = best_score(data, forward)
    return len(
        {
            position
            for (position, facing), score in forward.items()
            if score + backward.get((position, facing), float("inf")) == best
        }
    )


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
