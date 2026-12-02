from collections import Counter

pattern = "roygbv"


def make_step(pos: int, instr: str):
    next_pos = pattern.index(instr)
    if next_pos != pos:
        step = (next_pos - pos) % len(pattern)
    else:
        step = len(pattern)
    return step, next_pos


def part_1(inp: str, debug: bool):
    pos = 0
    distance = 0
    for next_ in inp:
        step, pos = make_step(pos, next_)
        distance += step

    print(distance)


def part_2(inp: str, debug: bool):
    pos = 0
    distance = 0

    instructions = Counter(inp)
    for i in pattern:
        if i not in instructions:
            instructions[i] = 0

    while sum(instructions.values()) > 0:
        for offset in range(len(pattern)):
            instr = pattern[(pos - offset) % len(pattern)]
            if instructions[instr] > 0:
                break

        instructions[instr] -= 1
        step, pos = make_step(pos, instr)
        distance += step

    print(distance)
