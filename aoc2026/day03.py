from pathlib import Path


def parse_map(data):
    trees = set()
    for row, line in enumerate(data.split("\n")):
        for col, c in enumerate(line):
            if c == "#":
                trees.add((row, col))
    return trees


def count_squares(trees):
    count = 0
    for (r1, c1) in trees:
        for (r2, c2) in trees:
            # Assume (r2, c2) = (r1, c1 + x) and check
            # if (r1 + x, c1) and (r1 + x, c1 + x) in trees
            if r1 != r2:
                continue
            if c2 <= c1:
                continue
            x = c2 - c1
            if (r1 + x, c1) in trees and (r1 + x, c1 + x) in trees:
                count += 1

    return count


def count_rotated_squares(trees):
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
    """
    count = 0
    for (r1, c1) in trees:
        for (r2, c2) in trees:
            a = r2 - r1
            b = c2 - c1
            # prevent double-counting
            if not (a >= 0 and b > 0):
                continue
            n3 = (r2 - b, c2 + a)
            n4 = (r1 - b, c1 + a)
            if n3 in trees and n4 in trees:
                count += 1

    return count


if __name__ == "__main__":
    data = Path("input/03.txt").read_text().strip()
    trees = parse_map(data)
    print("Part 1:", count_squares(trees))
    print("Part 2:", count_rotated_squares(trees))
