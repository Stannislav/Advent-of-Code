from collections import Counter
from pathlib import Path


lines = Path("input/day01.txt").read_text().strip().split("\n")
c = Counter(int(l) for l in lines)
n = [val for (val, _cnt) in c.most_common()]
print("Part 1:", n[0] * n[1] * n[2])
print("Part 2:", n[-1] * n[-2] * n[-3])
