from pathlib import Path


def parse_op(s):
    inner = s[1:-1]
    if inner.startswith("*"):
        a = int(inner[1:])
        return lambda i: i * a
    elif inner.startswith("/"):
        a = int(inner[1:])
        return lambda i: i // a
    elif inner[1:3] == "->":
        a = inner[0]
        b = inner[3]
        return lambda i: int(str(i).replace(a, b))
    elif inner == "oct":
        return lambda i: int(f"{i:o}")
    elif inner == "bksp":
        return lambda i: i // 10
    else:
        a = int(inner)
        return lambda i: i * 10 + a


def count(ops, max_iter = -1):
    # seen means seen as input to op; should skip if occurs again.
    seen = set()
    states = {0}
    n_iter = 0
    while (unseen_states := states - seen):
        next_states = set()
        for s in unseen_states:
            for op in ops:
                result = op(s)
                if result < 10000:
                    next_states.add(result)
        
        seen = seen.union(unseen_states)
        states = next_states

        # tick
        n_iter += 1
        if n_iter == max_iter:
            break

    return sum(seen.union(states))


if __name__ == "__main__":
    data = Path("input/05.txt").read_text().strip()
    ops = [parse_op(s) for s in data.split(" ")]

    print("Part 1:", count(ops, max_iter=3))
    print("Part 2:", count(ops))
