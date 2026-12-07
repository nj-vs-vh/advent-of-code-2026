import itertools
import pprint
from dataclasses import dataclass
from typing import Literal

import numpy as np

from utils import IntVec2D, Vec2D

# sys.setrecursionlimit(10000)


type Expression = IntVec2D | tuple[IntVec2D, str] | tuple[str, str, Literal["in"]] | tuple[str, str, Literal["out"]]
type Problem = dict[str, set[Expression]]


def parse_expression(e: str) -> tuple[str, Expression]:
    name, e = e.split(maxsplit=1)
    if e.startswith("is at"):
        x, y = e.removeprefix("is at").strip().split(",")
        expr: Expression = IntVec2D(int(x), int(y))
    elif e.startswith("is between "):
        ref1, ref2 = e.removeprefix("is between ").strip().split(" and ")
        if ref1 > ref2:
            ref1, ref2 = ref2, ref1
        expr = (ref1, ref2, "in")
    elif e.startswith("is "):
        xy, ref = e.removeprefix("is ").strip().split("from")
        x, y = xy.strip().split(",")
        expr = (IntVec2D(int(x), int(y)), ref.strip())
    else:
        raise ValueError(f"Can't parse {e}")
    return name, expr


def parse_problem(inp: str) -> Problem:
    res: Problem = {}
    for line in inp.splitlines():
        name, exp = parse_expression(line)
        res.setdefault(name, set()).add(exp)
    return res


def complexity(expr: Expression) -> int:
    match expr:
        case IntVec2D():
            return -1
        case (IntVec2D() as v, _):
            return abs(v[0]) + abs(v[1])
        case _:
            return 1000000000


def operands(exp: Expression) -> list[str]:
    match exp:
        case IntVec2D():
            return []
        case (IntVec2D(), ref):
            return [ref]
        case (ref1, ref2, _):
            return [ref1, ref2]


def _rename(s: str, from_: str, to: str) -> str:
    return to if s == from_ else s


def rename_operands(exp: Expression, from_: str, to: str) -> Expression:
    match exp:
        case IntVec2D():
            return exp
        case (IntVec2D() as d, ref):
            return (d, _rename(ref, from_, to))
        case (ref1, ref2, pos):
            return (_rename(ref1, from_, to), _rename(ref2, from_, to), pos)  # type: ignore


def eval(
    name: str,
    problem: Problem,
    dependents: list[str],
    cache: dict[str, IntVec2D | None],
    debug: bool,
    depth: int = 0,
) -> IntVec2D | None:
    log = lambda msg: print("  " * depth + msg) if debug else lambda x: x
    if cached := cache.get(name):
        log(f"{name} found in cache")
        return cached

    dependents_set = set(dependents)
    expression_candidates = sorted(problem[name], key=complexity)
    log(f"{name} - {len(expression_candidates)} candidate expressions with deps: {dependents}")
    for expr in expression_candidates:
        expr_operands = operands(expr)
        if dependents_set.intersection(expr_operands):
            log(f"{name} - not evaluating {expr}, self-referencing operands {expr_operands}")
            continue
        log(f"{name} - evaluating {expr}")

        child_dependents = [*dependents, name]
        match expr:
            case IntVec2D() as coords:
                res = coords
            case (IntVec2D() as delta, ref):
                r = eval(ref, problem, child_dependents, cache, debug, depth + 1)
                if r is None:
                    continue
                res = r + delta  # type: ignore
            case (ref1, ref2, "in"):
                r1 = eval(ref1, problem, child_dependents, cache, debug, depth + 1)
                if r1 is None:
                    continue
                r2 = eval(ref2, problem, child_dependents, cache, debug, depth + 1)
                if r2 is None:
                    continue
                res = (r1 + r2) // 2  # type: ignore
            case (ref1, ref2, "out"):
                r1 = eval(ref1, problem, child_dependents, cache, debug, depth + 1)
                if r1 is None:
                    continue
                r2 = eval(ref2, problem, child_dependents, cache, debug, depth + 1)
                if r2 is None:
                    continue
                res = r1 + 2 * (r2 - r1)  # type: ignore

        break
    else:
        # raise ValueError(f"Can't find valid expression for {name} (dependents: {dependents}")
        log(f"{name} - no evaluatable expression found")
        res = None

    # cache[name] = res
    return res  # type: ignore


def part_1(inp: str, debug: bool):
    print(
        eval(
            name="SHOVEL",
            problem=parse_problem(inp),
            dependents=[],
            cache={},
            debug=debug,
        )
    )


ZERO = Vec2D(0.0, 0.0)


@dataclass
class Constraint:
    coeffs: dict[str, float]
    free: Vec2D

    @staticmethod
    def from_expr(name: str, e: Expression) -> Constraint:
        match e:
            case IntVec2D() as coords:
                c = Constraint({}, coords)
            case (IntVec2D() as delta, ref):
                c = Constraint(
                    {ref: 1},
                    delta,
                )
            case (ref1, ref2, "in"):
                c = Constraint({ref1: 0.5, ref2: 0.5}, ZERO)
            case (ref1, ref2, "out"):
                c = Constraint({ref2: 2, ref1: -1}, ZERO)
        c.coeffs[name] = -1
        return c

    def __repr__(self) -> str:
        return "0 = " + (
            " + ".join([f"{coeff}*{name}" for name, coeff in sorted(self.coeffs.items())] + [str(self.free)])
        )


def compute_pseudoinverse(inp: str, debug: bool):
    constraints: list[Constraint] = []
    for name, exprs in parse_problem(inp).items():
        for expr in exprs:
            constraints.append(Constraint.from_expr(name, expr))

    if debug:
        pprint.pprint(constraints)

    terms = sorted(set(itertools.chain.from_iterable(c.coeffs for c in constraints)))

    A = np.zeros((2 * len(constraints), 2 * len(terms)))
    b = np.zeros(2 * len(constraints))
    for i, c in enumerate(constraints):
        for term, coeff in c.coeffs.items():
            j = terms.index(term)
            A[2 * i, 2 * j] = coeff
            A[2 * i + 1, 2 * j + 1] = coeff
        b[2 * i] = -c.free[0]
        b[2 * i + 1] = -c.free[1]

    A_plus = np.linalg.pinv(A)
    return terms, A, A_plus, b


def part_2(inp: str, debug: bool):
    terms, _, A_plus, b = compute_pseudoinverse(inp, debug)
    x = A_plus @ b
    i = terms.index("X")
    print(round(x[2 * i]), round(x[2 * i + 1]))
