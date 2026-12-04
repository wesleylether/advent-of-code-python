from modules import List, digits
from modules.advent_of_code import solve

ParsedData = List[int | None]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        digits(data)
        .enumerate_map(lambda i, size: [None if i % 2 else i // 2] * size)
        .flatten()
    )


def compact_blocks(disk: ParsedData) -> ParsedData:
    disk = disk.deepcopy()
    left, right = 0, len(disk) - 1
    while left < right:
        if disk[left] is not None:
            left += 1
        elif disk[right] is None:
            right -= 1
        else:
            disk.swap_items(left, right)

    return disk


def compact_files(disk: ParsedData) -> ParsedData:
    disk = disk.deepcopy()
    files, gaps = {}, List()
    for block in disk.enumerate_map(lambda i, f: (i, f)).group_runs(lambda b: b[1]):
        start, file_id = block[0]
        if file_id is None:
            gaps.append([start, len(block)])
        else:
            files[file_id] = (start, len(block))

    for file_id in sorted(files, reverse=True):
        start, size = files[file_id]
        gap = gaps.find(lambda g: g[0] < start and g[1] >= size)
        if gap is None:
            continue

        disk[gap[0] : gap[0] + size] = [file_id] * size
        disk[start : start + size] = [None] * size
        gap[0] += size
        gap[1] -= size

    return disk


def checksum(disk: ParsedData) -> int:
    return disk.enumerate_map(lambda i, file_id: i * (file_id or 0)).sum()


def part_one(data: ParsedData):
    return checksum(compact_blocks(data))


def part_two(data: ParsedData):
    return checksum(compact_files(data))


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
