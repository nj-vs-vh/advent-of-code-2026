import numpy as np

from utils import Map2D


def parse(inp: str) -> dict[int, set[int]]:
    al = {int(from_): {int(to_) for to_ in to.split(",")} for from_, to in (s.split("-") for s in inp.splitlines())}
    for from_, tos in list(al.items()):
        for to in tos:
            al.setdefault(to, set()).add(from_)
    return al


def part_1(inp: str, debug: bool):
    adj = parse(inp)

    current = set[int]()
    for from_, tos in adj.items():
        if len(tos) < 4:
            current.add(from_)
    visited = current.copy()

    while len(current) > 1:
        next = set[int]()
        for f in current:
            for t in adj[f]:
                if t not in visited:
                    next.add(t)
        visited.update(next)
        current = next

    print(current)


def order_layer(start: int, layer: set[int], adj: dict[int, set[int]]) -> list[int]:
    res = []
    current = start
    while True:
        res.append(current)
        candidates = [n for n in adj[current] if n in layer and n not in res]
        if not candidates:
            break
        current = next(iter(candidates))
    return res


def part_2(inp: str, debug: bool):
    adj = parse(inp)

    current = set[int]()
    corners = set[int]()
    for from_, tos in adj.items():
        if len(tos) < 4:
            current.add(from_)
        if len(tos) == 2:
            corners.add(from_)

    outer_layer = order_layer(next(iter(corners)), current, adj)
    side = len(outer_layer) // 4

    coords = dict[int, tuple[int, int]]()
    for i, n in enumerate(outer_layer):
        x = max(i - side, 0) if i <= 2 * side else min(side, 4 * side - i)
        y = min(i, side) if i <= 2 * side else max(0, 3 * side - i)
        coords[n] = (x, y)

    current_layer = outer_layer.copy()
    visited = set(current_layer)
    while current_layer:
        current_layer_side = len(current_layer) // 4
        next_layer: list[int] = []
        visited.update(current_layer)
        for i, n in enumerate(current_layer):
            candidates = [c for c in adj[n] if c not in visited]
            if not candidates:
                continue

            n_next = candidates[0]
            x, y = coords[n]
            match i // current_layer_side:
                case 0:
                    x += 1
                case 1:
                    y -= 1
                case 2:
                    x -= 1
                case 3:
                    y += 1

            coords[n_next] = (x, y)
            next_layer.append(n_next)

        current_layer = next_layer

    if debug:
        m: Map2D[int | None] = Map2D.filled(side + 1, side + 1, None)
        for n, (x, y) in coords.items():
            m.set(y, x, n)

        print(m.at(side // 2, side // 2))

        print(m.format(lambda n: f"{n: ^6}" if n is not None else " " * 6))

    anchors = [1, 2, 3]
    xys = np.array([coords[n] for n in anchors]).T
    uvs = np.array([(47, 30), (29, 59), (56, 35)]).T

    dxdy = np.column_stack((xys[:, 1] - xys[:, 0], xys[:, 2] - xys[:, 0]))
    dudv = np.column_stack((uvs[:, 1] - uvs[:, 0], uvs[:, 2] - uvs[:, 0]))

    R = dudv @ np.linalg.inv(dxdy)
    t = uvs[:, 0] - R @ xys[:, 0]

    print(R @ np.array(coords[2026]) + t)
