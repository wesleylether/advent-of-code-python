import builtins
import sys
from pathlib import Path

from modules.advent_of_code import dd, ddd, pp
from modules.automaton import life_step
from modules.data_structures import *  # noqa: F403
from modules.data_structures import __all__ as _data_structures
from modules.enums import Direction, Flip, Navigation, Rotation
from modules.hashing import md5
from modules.math import *  # noqa: F403
from modules.math import __all__ as _math
from modules.parsing import blocks, digits, ints, lines, restore_first_line
from modules.search import (
    a_star,
    bfs,
    dijkstra,
    dijkstra_distances,
    find_cycle,
    nth_state,
    shortest_distance,
)

__all__ = [
    *_data_structures,
    *_math,
    "Direction",
    "Flip",
    "Navigation",
    "Rotation",
    "a_star",
    "bfs",
    "blocks",
    "digits",
    "dijkstra",
    "dijkstra_distances",
    "find_cycle",
    "ints",
    "life_step",
    "lines",
    "md5",
    "nth_state",
    "restore_first_line",
    "shortest_distance",
]

# Debug helpers are available in every day without an import, just like print.
# Their types for the editor live in __builtins__.pyi in the project root.
for _debug in (dd, ddd, pp):
    setattr(builtins, _debug.__name__, _debug)

# The tools of one year live in <year>/year_modules/. A day runs from <year>/<DD>/, so put its
# year folder on sys.path to make `from year_modules.intcode import Intcode` work.
# It goes in front, so it wins from other year folders that PyCharm puts on the path as Sources Root.
_year_folder = Path(sys.argv[0]).resolve().parent.parent
if (_year_folder / "year_modules").is_dir():
    sys.path.insert(1, str(_year_folder))
