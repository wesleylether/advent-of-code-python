from modules import Direction, List, bfs, md5
from modules.advent_of_code import solve

ParsedData = str
State = tuple[tuple[int, int], str]

DOORS = {
    "U": Direction.Up,
    "D": Direction.Down,
    "L": Direction.Left,
    "R": Direction.Right,
}
VAULT = (3, 3)


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return data.strip()


def neighbors(passcode: str):
    def moves(state: State) -> List[State]:
        position, path = state
        if position == VAULT:
            return List()

        return (
            List(DOORS.items())
            .zip(md5(passcode + path))
            .filter(lambda door: door[1] in "bcdef")
            .map(lambda door: (door[0][1].move(position), path + door[0][0]))
            .filter(lambda s: 0 <= s[0][0] <= 3 and 0 <= s[0][1] <= 3)
        )

    return moves


def paths(passcode: str) -> List[str]:
    return (
        List(bfs(((0, 0), ""), neighbors(passcode)))
        .filter(lambda found: found[0][0] == VAULT)
        .map(lambda found: found[0][1])
    )


def part_one(data: ParsedData):
    return paths(data).first()


def part_two(data: ParsedData):
    return paths(data).map(len).max()


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
