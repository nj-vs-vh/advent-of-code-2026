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

    # k = one-based index of operation; k_plus is minimal sufficient to create i elements
    k_plus = (-1 + math.sqrt(1 - 8 * (n - i))) / 2
    k = int(k_plus) + 1
    len_at_k = n + (k) * (k + 1) // 2
    sub_idx = len_at_k - i - 1
    i_orig = k - 1 + sub_idx
    return char_at(seed, i_orig)


def part_2(inp: str, debug: bool):
    ext, start, length = parse(inp)
    start += 100000000000000

    for i in range(start - 1, start + length - 1):
        print(char_at(ext, i), end="")
    print()
