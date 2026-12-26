import math
from pathlib import Path


OFFSET = 100000000000000


def parse_data(data):
    values = []
    for line in data.strip().splitlines():
        left, colon, right = line.partition(": ")
        assert colon
        values.append(right)
    return values[0], int(values[1]), int(values[2])


def generate_old(seed, start, length):
    len_need = start + length
    
    
    def step(s, x):
        return s + s[x:x + x + 1][::-1]
    
    n = 0
    while len(seed) < len_need:
        seed = step(seed, n)
        n += 1
    
    return seed[start:start + length]


def generate(seed, start, length):
    x = len(seed)
    known = {pos: c for pos, c in enumerate(seed, 1)}
    
    def find_letter(pos):
        if pos not in known:
            N = math.ceil((-1 + math.sqrt(1 + 8 * (pos - x))) / 2)
            d = pos - (x + N * (N - 1) / 2)
            known[pos] = find_letter(N + N - d)
        return known[pos]
    
    return "".join(find_letter(n) for n in range(start, start + length))


if __name__ == "__main__":
    data = Path("input/08.txt").read_text()
    seed, start, length = parse_data(data)
    print("Part 1:", generate(seed, start, length))
    print("Part 2:", generate(seed, start + OFFSET, length))
