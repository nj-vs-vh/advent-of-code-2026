import itertools

from utils import Map2D


def part_1(inp: str, debug: bool):
    trees = [{i for i, ch in enumerate(line) if ch == "#"} for line in inp.splitlines()]
    counter = 0
    for y1, row_trees in enumerate(trees):
        for x1, x2 in itertools.combinations_with_replacement(sorted(row_trees), r=2):
            if x2 <= x1:
                continue
            y2 = y1 + (x2 - x1)
            if y2 >= len(trees):
                continue
            if x1 in trees[y2] and x2 in trees[y2]:
                # print(y1, x1, y2, x2)
                counter += 1
    print(counter)


def part_2(inp: str, debug: bool):
    trees = [{i for i, ch in enumerate(line) if ch == "#"} for line in inp.splitlines()]
    counter = 0
    for y1, row_trees in enumerate(trees):
        for x1 in row_trees:
            for y2 in range(y1 + 1):
                for x2 in trees[y2]:
                    if x2 <= x1:
                        continue
                    dx = abs(x2 - x1)
                    dy = abs(y2 - y1)
                    if (
                        y1 + dx < len(trees)
                        and y2 + dx < len(trees)
                        and x1 + dy in trees[y1 + dx]
                        and x2 + dy in trees[y2 + dx]
                    ):
                        counter += 1
    print(counter)


def part_2_alt(inp: str, debug: bool):
    is_tree = Map2D.parse(inp, lambda ch: ch == "#")
    trees = set(
        itertools.chain.from_iterable([(x, y) for x, t in enumerate(row) if t] for y, row in enumerate(is_tree.content))
    )
    counter = 0
    while trees:
        (x1, y1) = trees.pop()
        is_tree.set(y1, x1, False)
        for x2, y2 in trees:
            dx = x2 - x1
            dy = y2 - y1
            # if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
            if is_tree.at(y1 + dx, x1 - dy) and is_tree.at(y2 + dx, x2 - dy):
                counter += 1
    print(counter)
