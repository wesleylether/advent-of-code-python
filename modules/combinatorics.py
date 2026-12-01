from math import sqrt
from typing import Iterator, TypeVar, Any, Dict

T = TypeVar("T")


def _coord(box: Any) -> tuple[float, float, float]:
    """Extract (x, y, z) from an object or dict-like `box`."""
    if isinstance(box, dict):
        return float(box["x"]), float(box["y"]), float(box["z"])
    # attribute-style
    return float(getattr(box, "x")), float(getattr(box, "y")), float(getattr(box, "z"))


def connect(
    boxes: Sequence[Any], maxConnections: int | float = float("inf")
) -> Dict[str, Any]:
    """
    Connect boxes by iteratively merging the closest pair of circuits.

    Mirrors the provided JS logic:
      - `boxes` contain `x, y, z` and a mutable `circuit` attribute/list reference.
      - If a `box` lacks `circuit`, it will be initialized to `[box]`.
      - Returns a dict with keys: `circuits` (list of unique circuits) and `last` (last chosen pair).
    """
    # Ensure every box has a circuit list reference
    for box in boxes:
        if isinstance(box, dict):
            if "circuit" not in box or box["circuit"] is None:
                box["circuit"] = [box]
        else:
            if not hasattr(box, "circuit") or getattr(box, "circuit") is None:
                setattr(box, "circuit", [box])

    # Pairs of boxes sorted by Euclidean distance (closest first)
    closest = sorted(
        list(combine(boxes, 2)),
        key=lambda pair: (lambda a, b: distance3D(*_coord(a), *_coord(b)))(
            pair[0], pair[1]
        ),
    )

    # Helper to get unique circuit lists still referenced by boxes
    def unique_circuits() -> PyList[list[Any]]:
        uniq: Dict[int, list[Any]] = {}
        for b in boxes:
            c = b["circuit"] if isinstance(b, dict) else getattr(b, "circuit")
            uniq[id(c)] = c
        return list(uniq.values())

    index = 0
    max_index = min(int(maxConnections), len(closest))
    while index < max_index:
        a, b = closest[index]

        from_c = b["circuit"] if isinstance(b, dict) else getattr(b, "circuit")
        to_c = a["circuit"] if isinstance(a, dict) else getattr(a, "circuit")

        # Not doing anything counts as a connection :'(
        if from_c is to_c:
            index += 1
            # Early exit if all merged
            if len(unique_circuits()) == 1:
                break
            continue

        # Reassign all boxes in from_c to to_c and merge the lists
        for bx in list(from_c):
            if isinstance(bx, dict):
                bx["circuit"] = to_c
            else:
                setattr(bx, "circuit", to_c)
        to_c.extend(from_c)

        if len(unique_circuits()) == 1:
            break

        index += 1

    last = closest[index] if index < len(closest) else None
    return {"circuits": unique_circuits(), "last": last}
