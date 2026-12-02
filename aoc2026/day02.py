from collections import Counter
from pathlib import Path

program = Path("input/02.txt").read_text().strip()
pattern = "roygbv"
n = len(pattern)
dist = {}
for x1, c1 in enumerate(pattern):
    for x2, c2 in enumerate(pattern):
        d = (x2 - x1) % n
        if d == 0:
            d = 6
        if c1 not in dist:
            dist[c1] = {}
        dist[c1][c2] = d


def travel(program):
    total = 0
    c_prev = "r"
    for c in program:
        total += dist[c_prev][c]
        c_prev = c
    return total


def travel2(program):
    cnt = Counter(program)
    new_program = ""
    for c in "rvbgyo":
        new_program += c * cnt[c]
    return travel(new_program)


if __name__ == "__main__":
    print("Part 1:", travel(program))
    print("Part 2:", travel2(program))
