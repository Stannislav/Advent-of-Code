from pathlib import Path


def parse_map(data):
    trees = set()
    for row, line in enumerate(data.split("\n")):
        for col, c in enumerate(line):
            if c == "#":
                trees.add((row, col))
    return trees


def count(trees, can_rotate=True):
    """
    Example square:

    ....#.
    #.....
    ......
    .....#
    .#....


    Given offsets a, b (= 3, 1 in the example above) the four nodes are
    (r1, c1) = (r4 + b, c4 - a)
    (r2, c2) = (r1 + a, c1 + b)
    (r3, c3) = (r2 - b, c2 + a)
    (r4, c4) = (r3 - a, c3 - b) = (r1 - b, c1 + a)

    Part 1 is a special case where a = 0 (can_rotate=False).
    """
    count = 0
    for (r1, c1) in trees:
        for (r2, c2) in trees:
            a = r2 - r1
            b = c2 - c1
            # prevent double-counting
            if not (a >= 0 and b > 0):
                continue
            if (not can_rotate) and a != 0:
                continue
            n3 = (r2 - b, c2 + a)
            n4 = (r1 - b, c1 + a)
            if n3 in trees and n4 in trees:
                count += 1

    return count


if __name__ == "__main__":
    data = Path("input/03.txt").read_text().strip()
    trees = parse_map(data)
    print("Part 1:", count(trees, can_rotate=False))
    print("Part 2:", count(trees))
