import itertools
import math


def parse(inp: str) -> tuple[str, int, int]:
    s1, s2, s3 = inp.splitlines()
    return s1.split(":")[1].strip(), int(s2.split(":")[1]), int(s3.split(":")[1])


def part_1(inp: str, debug: bool):
    seed, start, length = parse(inp)

    string = seed
    for k in itertools.count():
        add = string[2 * k : k - 1 : -1] if k > 0 else string[0]
        string += add
        if debug:
            print(f"{k} -> {string}")
        if len(string) >= start + length:
            break

    print(string[start - 1 : start + length - 1])


def char_at(seed: str, i: int) -> str:
    n = len(seed)
    if i < len(seed):
        return seed[i]

    # k_plus is minimal sufficient one-based index of string expansion to create i elements
    k_plus = (-1 + math.sqrt(1 - 8 * (n - i))) / 2
    # round fractional k_plus up, but also add one when it aligns exactly
    k = int(k_plus) + 1
    # knowing k we know the length of the string
    length = n + (k) * (k + 1) // 2
    # then, the position of the letter in question in the last copied-and-inverted segment
    segment_i = length - i - 1
    # finallly, we know the position where it was copied from (converting k to 0-based for str indexing)
    i_src = k - 1 + segment_i
    return char_at(seed, i_src)


def part_2(inp: str, debug: bool):
    ext, start, length = parse(inp)
    start += 100000000000000

    for i in range(start - 1, start + length - 1):
        print(char_at(ext, i), end="")
    print()
