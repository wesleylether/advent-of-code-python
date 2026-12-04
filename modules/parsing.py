import re

from modules.data_structures.list import List

_INT_PATTERN = re.compile(r"-?\d+")
_UINT_PATTERN = re.compile(r"\d+")


def lines(data: str) -> List[str]:
    """Split puzzle input into lines."""
    return List(data.splitlines())


def blocks(data: str) -> List[str]:
    """Split puzzle input into blocks separated by an empty line."""
    return List(data.strip("\n").split("\n\n"))


def ints(text: str, signed: bool = True) -> List[int]:
    """All integers in a string: "p=3,-4 v=1" -> [3, -4, 1]."""
    pattern = _INT_PATTERN if signed else _UINT_PATTERN
    return List(pattern.findall(text)).map(int)


def digits(text: str) -> List[int]:
    """All single digits in a string: "1a23" -> [1, 2, 3]."""
    return List(text).filter(str.isdigit).map(int)


def restore_first_line(data: str) -> str:
    """Put back the leading spaces of the first line that stripping the input removed.

    For inputs that are a drawing with lines of equal width: the first line is
    right-aligned to the widest line again.
    """
    first, *rest = data.split("\n")
    width = max(len(line) for line in data.split("\n"))
    return "\n".join([first.rjust(width), *rest])
