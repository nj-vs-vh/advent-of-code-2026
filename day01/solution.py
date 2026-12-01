from collections import Counter
import heapq
from math import prod
import operator


def _counter(inp: str) -> Counter:
    ids = map(int, inp.splitlines())
    return Counter(ids)


def part_1(inp: str, debug: bool):
    c = _counter(inp)
    print(prod([id for id, _ in c.most_common(n=3)]))


def part_2(inp: str, debug: bool):
    c = _counter(inp)
    smallest = heapq.nsmallest(3, c.items(), key=operator.itemgetter(1))
    print(prod([id for id, _ in smallest]))
