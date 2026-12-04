from modules import List
from modules.advent_of_code import solve
from year_modules.intcode import Intcode

ParsedData = Intcode


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    return Intcode.from_string(data)


def network(program: Intcode):
    """Yields every packet (x, y) that is sent to address 255 and, once the
    network is idle, every packet the NAT sends to address 0."""
    computers = List(range(50)).map(lambda address: program.copy())
    queues = {address: [address] for address in range(50)}
    nat = None
    while True:
        idle = True
        for address, computer in computers.enumerate():
            output = computer.run(*(queues[address] or [-1]))
            idle &= not queues[address] and not output
            queues[address] = []
            for target, x, y in output.chunk(3):
                if target == 255:
                    nat = x, y
                    yield "nat", nat
                else:
                    queues[target] += [x, y]
        if idle and nat:
            queues[0] += list(nat)
            yield "wake", nat


def part_one(data: ParsedData):
    return next(packet for kind, packet in network(data) if kind == "nat")[1]


def part_two(data: ParsedData):
    previous = None
    for kind, (_, y) in network(data):
        if kind == "wake":
            if y == previous:
                return y
            previous = y


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
