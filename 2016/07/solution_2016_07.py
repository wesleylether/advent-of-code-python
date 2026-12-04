import re

from modules import List, lines
from modules.advent_of_code import solve

ParsedData = List[tuple[List[str], List[str]]]


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return (
        lines(data)
        .map(lambda line: List(re.split(r"[\[\]]", line)))
        .map(lambda parts: (parts[::2], parts[1::2]))
    )


def abbas(part: str) -> bool:
    return List(part).window(4).any(lambda w: w[0] == w[3] != w[1] == w[2])


def abas(part: str) -> List[str]:
    return List(part).window(3).filter(lambda w: w[0] == w[2] != w[1]).map(List.join)


def supports_tls(address) -> bool:
    supernets, hypernets = address
    return supernets.any(abbas) and hypernets.none(abbas)


def supports_ssl(address) -> bool:
    supernets, hypernets = address
    return (
        supernets.map(abas)
        .chain()
        .any(lambda aba: hypernets.any(lambda part: aba[1] + aba[0] + aba[1] in part))
    )


def part_one(data: ParsedData):
    return data.count_if(supports_tls)


def part_two(data: ParsedData):
    return data.count_if(supports_ssl)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
