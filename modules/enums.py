from enum import Enum


class BaseEnum(Enum):
    def __str__(self):
        return self.name


class Direction(BaseEnum):
    Up = (0, -1)
    UpRight = (1, -1)
    Right = (1, 0)
    DownRight = (1, 1)
    Down = (0, 1)
    DownLeft = (-1, 1)
    Left = (-1, 0)
    UpLeft = (-1, -1)

    @property
    def dx(self) -> int:
        return self.value[0]

    @property
    def dy(self) -> int:
        return self.value[1]

    def move(self, position: tuple[int, int], steps: int = 1) -> tuple[int, int]:
        """Position after `steps` steps in this direction (y grows downwards)."""
        return position[0] + self.dx * steps, position[1] + self.dy * steps

    def turn_right(self) -> "Direction":
        return Direction((-self.dy, self.dx))

    def turn_left(self) -> "Direction":
        return Direction((self.dy, -self.dx))

    def opposite(self) -> "Direction":
        return Direction((-self.dx, -self.dy))

    @classmethod
    def orthogonal(cls) -> list["Direction"]:
        return [cls.Up, cls.Right, cls.Down, cls.Left]

    @classmethod
    def from_arrow(cls, arrow: str) -> "Direction":
        """Direction for one of the arrow characters `^`, `>`, `v` or `<`."""
        return {"^": cls.Up, ">": cls.Right, "v": cls.Down, "<": cls.Left}[arrow]


class Navigation(BaseEnum):
    North = (0, -1)
    NorthEast = (1, -1)
    East = (1, 0)
    SouthEast = (1, 1)
    South = (0, 1)
    SouthWest = (-1, 1)
    West = (-1, 0)
    NorthWest = (-1, -1)


class Rotation(BaseEnum):
    R90 = 1
    R180 = 2
    R270 = 3


class Flip(BaseEnum):
    Horizontal = 1
    Vertical = 2
