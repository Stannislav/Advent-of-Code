import math
from pathlib import Path


OFFSET = 100000000000000


def parse_data(data):
    values = []
    for line in data.strip().splitlines():
        _left, colon, right = line.partition(": ")
        assert colon
        values.append(right)
    return values[0], int(values[1]), int(values[2])



"""Generate password from seed.

For each position in the output slots, trace its value back to the seed.

Each Nth iteration adds a new block of lenth N. A character in block N at offset
d originates from position N + (N - d). (All indexes are 1-based). If the origin letter
is unknown either, then we simply recurse. So, all we need to compute are N and d.

If the length of the seed is x, then after N iterations it's length becomes:

    L = x + 1 + 2 + 3 + ... + N
    = x + N(N + 1)/2

This can be written as:

    N^2 + N - 2(L - x) = 0

Solving for positive N gives:

    N = (-1 + sqrt(1 + 8(L - x))) / 2

L above is the position of the last letter, therefore using all other positions in that
block will give fractional values smaller than N and we have to round up using ceil. So,
all-in-all we get:

    N = ceil((-1 + sqrt(1 + 8(pos - x))) / 2)

To get the offset, we need the length after (N-1) iterations and its difference to pos.
Therefore:

    d = pos - (x + (N - 1) * N / 2)

Consiser the following example:

    Seed: abcde
    
    Step 11
    abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
              ^^^^^^^^^^^                                       vvvvvvvvvvv
    abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc

Let's find the origin of the 3rd letter in the final block: 'a' at pos=63.
Using the formulas above we get:

    x = len(seed) = 5
    N = ceil((-1 + sqrt(1 + 8*(63 - 5))) / 2)
      = ceil(10.28...)
      = 11
    d = 63 - (5 + 10 * 11 / 2)
      = 3
    origin = 11 + (11 - 3)
           = 19

We can verify that the letter at position 19 is an 'a' indeed. It's not part of the
original seed, so, we'd recurse with pos=19 to find it.
"""
def generate(seed, start, length):
    x = len(seed)
    known = {pos: c for pos, c in enumerate(seed, 1)}
    
    def find_letter(pos):
        if pos not in known:
            N = math.ceil((-1 + math.sqrt(1 + 8 * (pos - x))) / 2)
            d = pos - (x + (N - 1) * N / 2)
            known[pos] = find_letter(N + N - d)
        return known[pos]
    
    return "".join(find_letter(n) for n in range(start, start + length))


if __name__ == "__main__":
    data = Path("input/08.txt").read_text()
    seed, start, length = parse_data(data)
    print("Part 1:", generate(seed, start, length))
    print("Part 2:", generate(seed, start + OFFSET, length))
