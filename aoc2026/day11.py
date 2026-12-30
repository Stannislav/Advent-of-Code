from pathlib import Path


def parse_line(line):
    rest, if_, cond = line.partition(" if ")
    if cond:
        prefix = cond[:6]
        x = int(cond[6:])
        match(prefix):
            case "acc < ":
                c = lambda acc: acc < x
            case "acc > ":
                c = lambda acc: acc > x
            case _:
                raise ValueError(f"can't parse condition: {cond!r}")
    else:
        c = None
    assert rest.startswith("acc = ")
    expr = rest.removeprefix("acc = ")
    if expr.startswith("acc + "):
        value = int(expr.removeprefix("acc + "))
        e = lambda acc: acc + value
    elif expr.endswith(" - acc"):
        value = int(expr.removesuffix(" - acc"))
        e = lambda acc: value - acc
    else:
        raise ValueError(f"can't parse expression: {expr!r}")
    return (e, c, line)

def parse_data(data):
    return [parse_line(line) for line in data.strip().splitlines()]
        


def run(prog, n):
    acc = n
    for e, c, line in prog:
        if c is None or c(acc):
            acc = e(acc)
    return acc


if __name__ == "__main__":
    data = Path("input/11.txt").read_text()
    prog = parse_data(data)
    print("Part 1:", run(prog, 2026))
