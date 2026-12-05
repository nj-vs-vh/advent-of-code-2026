from dataclasses import dataclass
from collections.abc import Callable
import sys

sys.setrecursionlimit(10000)


@dataclass
class Button:
    expr: str
    press: Callable[[int], int]

    @staticmethod
    def parse(expr: str) -> Button:
        expr = expr.strip("[]")
        if expr.startswith("*"):
            return Button(expr, lambda v: v * int(expr.removeprefix("*")))
        elif expr.startswith("/"):
            return Button(expr, lambda v: v // int(expr.removeprefix("/")))
        elif "->" in expr:
            from_, to = expr.split("->")
            return Button(expr, lambda v: int(str(v).replace(from_, to)))
        elif expr == "oct":
            return Button(expr, lambda v: int(oct(v).removeprefix("0o")))
        elif expr == "bksp":
            return Button(expr, lambda v: v // 10)
        else:
            return Button(expr, lambda v: v * 10 + int(expr))


def recurse(
    state: int,
    depth: int,
    buttons: list[Button],
    maxdepth: int | None,
    visited: set[int],
    pruned: bool,
    debug: bool,
):
    visited.add(state)
    if maxdepth is not None and depth >= maxdepth:
        return
    for b in buttons:
        next_state = b.press(state)

        if next_state // 10000 >= 1:
            continue

        if not pruned or next_state not in visited:
            if debug:
                print(f"{'  ' * depth}{state}->[{b.expr}]->{next_state}")
            recurse(
                state=next_state,
                depth=depth + 1,
                buttons=buttons,
                maxdepth=maxdepth,
                visited=visited,
                pruned=pruned,
                debug=debug,
            )


def part_1(inp: str, debug: bool):
    buttons = [Button.parse(b) for b in inp.split()]
    if debug:
        print(*buttons, sep="\n")
    visited = set[int]()
    recurse(
        state=0,
        depth=0,
        buttons=buttons,
        maxdepth=3,
        visited=visited,
        pruned=False,
        debug=debug,
    )
    print(sorted(visited))
    print(sum(visited))


def part_2(inp: str, debug: bool):
    buttons = [Button.parse(b) for b in inp.split()]
    visited = set[int]()
    recurse(
        state=0,
        depth=0,
        buttons=buttons,
        maxdepth=None,
        visited=visited,
        pruned=True,
        debug=False,
    )
    print(sum(visited))
