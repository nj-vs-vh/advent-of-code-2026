def shortest_stride(code: str):
    symbols = [(i, s) for i, s in enumerate(code.strip()) if s != "?"]
    for stride in range(1, len(code) + 1):
        symbols_wrapped: dict[int, str] = {}
        for i, s in symbols:
            wrapped = i % stride
            if symbols_wrapped.setdefault(wrapped, s) != s:
                break
        else:
            return stride
    raise RuntimeError("Stride not found")


def part_1(inp: str, debug: bool):
    answer = 0
    for code in inp.splitlines():
        answer += shortest_stride(code)
    print(answer)


def part_2(inp: str, debug: bool):
    print(shortest_stride("".join(inp.splitlines())))
