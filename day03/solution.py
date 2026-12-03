import itertools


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
