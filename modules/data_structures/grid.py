from copy import deepcopy
from enum import Enum, Flag, auto
from functools import cache

from modules.data_structures.list import List
from modules.search import bfs


class GridValueType(Enum):
    String = auto()
    Int = auto()
    List = auto()
    Tuple = auto()
    Dict = auto()
    Set = auto()
    Float = auto()
    Bool = auto()
    NoneType = auto()


class GridOrientation(Flag):
    Horizontal = auto()
    Vertical = auto()
    Diagonal = auto()

    Up = auto()
    Down = auto()
    Left = auto()
    Right = auto()
    UpLeft = auto()
    UpRight = auto()
    DownLeft = auto()
    DownRight = auto()

    Orthogonal = Horizontal | Vertical
    All = Horizontal | Vertical | Diagonal


@cache
def _offsets(orientations: GridOrientation) -> tuple[tuple[int, int], ...]:
    """The (dx, dy) steps that `orientations` allows."""
    return tuple(
        (dx, dy)
        for dy in range(-1, 2)
        for dx in range(-1, 2)
        if (dx or dy)
        and (
            (orientations & GridOrientation.Horizontal and dy == 0)
            or (orientations & GridOrientation.Vertical and dx == 0)
            or (orientations & GridOrientation.Diagonal and dx != 0 and dy != 0)
            or (orientations & GridOrientation.Up and (dx, dy) == (0, -1))
            or (orientations & GridOrientation.Down and (dx, dy) == (0, 1))
            or (orientations & GridOrientation.Left and (dx, dy) == (-1, 0))
            or (orientations & GridOrientation.Right and (dx, dy) == (1, 0))
            or (orientations & GridOrientation.UpLeft and (dx, dy) == (-1, -1))
            or (orientations & GridOrientation.UpRight and (dx, dy) == (1, -1))
            or (orientations & GridOrientation.DownLeft and (dx, dy) == (-1, 1))
            or (orientations & GridOrientation.DownRight and (dx, dy) == (1, 1))
        )
    )


class Grid:
    def __init__(self, width, height, default=None, overlap=False):
        self.width = width
        self.height = height
        self.default = default
        self.overlap = overlap
        self.grid = [[deepcopy(default) for _ in range(width)] for _ in range(height)]

    @classmethod
    def from_string(cls, string, grid_type: GridValueType = GridValueType.String):
        lines = string.splitlines()
        height = len(lines)
        width = max(len(line) for line in lines)
        grid = cls(width, height)
        grid.init_with_string(string, grid_type)
        return grid

    @classmethod
    def from_points(cls, points, value="#", default=" "):
        """Grid that just fits `points`, marked with `value` (for drawn answers)."""
        xs, ys = [x for x, _ in points], [y for _, y in points]
        grid = cls(max(xs) - min(xs) + 1, max(ys) - min(ys) + 1, default)
        for x, y in points:
            grid[x - min(xs), y - min(ys)] = value
        return grid

    def init_with_string(self, string, grid_type: GridValueType):
        for y, row in enumerate(string.splitlines()):
            for x, cell in enumerate(row):
                match grid_type:
                    case GridValueType.String:
                        self.grid[y][x] = str(cell)
                    case GridValueType.Int:
                        self.grid[y][x] = int(cell)
                    case _:
                        self.grid[y][x] = cell

    def __str__(self):
        return "\n".join("".join(str(cell) for cell in row) for row in self.grid)

    def __getitem__(self, key):
        x, y = key

        if not self.overlap:
            if x < 0 or y < 0 or x >= self.width or y >= self.height:
                raise IndexError

        return self.grid[y % self.height][x % self.width]

    def __setitem__(self, key, value):
        x, y = key

        if not self.overlap:
            self.grid[y][x] = value
        else:
            self.grid[y % self.height][x % self.width] = value

    def __iter__(self):
        """Yields `(value, (x, y))` row by row; safe to nest."""
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                yield cell, (x, y)

    def __contains__(self, position):
        return self.is_valid(position)

    def get(self, position, default=None):
        """Value at `position`, or `default` when it lies outside the grid."""
        if not self.overlap and not self.is_valid(position):
            return default

        return self[position]

    def values(self):
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                yield cell

    def positions(self):
        for y in range(self.height):
            for x in range(self.width):
                yield x, y

    def count(self, func) -> int:
        """Number of cells for which `func(value, position)` is truthy."""
        return sum(1 for value, position in self if func(value, position))

    def neighbors(
        self,
        position,
        orientations: GridOrientation = GridOrientation.All,
    ):
        x, y = position
        return {
            (self.grid[y + dy][x + dx], (x + dx, y + dy))
            for dx, dy in _offsets(orientations)
            if 0 <= x + dx < self.width and 0 <= y + dy < self.height
        }

    def adjacent(
        self,
        position,
        orientations: GridOrientation = GridOrientation.All,
    ):
        return [item[0] for item in self.neighbors(position, orientations)]

    def regions(
        self, key=None, orientations: GridOrientation = GridOrientation.Orthogonal
    ) -> List[set[tuple[int, int]]]:
        """Connected groups of positions whose values (or `key(value)`) are equal."""
        key = key or (lambda value: value)
        seen: set[tuple[int, int]] = set()
        regions = List()
        for position in self.positions():
            if position in seen:
                continue

            group = key(self[position])
            region = {
                pos
                for pos, _ in bfs(
                    position,
                    lambda p: [
                        n for v, n in self.neighbors(p, orientations) if key(v) == group
                    ],
                )
            }
            seen |= region
            regions.append(region)

        return regions

    def rows(self) -> List[List]:
        return List(self.grid).map(List)

    def columns(self) -> List[List]:
        return List(self.grid).transpose()

    def search(self, value):
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell == value:
                    return x, y
        return None

    def find(self, value):
        return self.search(value)

    def search_all(self, value):
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell == value:
                    yield x, y

    def find_all(self, value) -> List[tuple[int, int]]:
        return List(self.search_all(value))

    def count_value(self, value) -> int:
        return sum(row.count(value) for row in self.grid)

    def sum_values(self):
        return sum(cell for cell in self.values() if cell is not None)

    def copy(self):
        return deepcopy(self)

    def print(self):
        print(self)

    def is_valid(self, position):
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height
