from pathlib import Path


def solve(barcode):
    """
    """

    def check_len(n):
        seq = ["?"] * n
        pos = 0
        while pos < len(barcode):
            for i in range(n):
                if pos + i >= len(barcode):
                    return True
                if (c := barcode[pos + i]) != "?":
                    if seq[i] == "?":
                        seq[i] = c
                    elif seq[i] != c:
                        return False
            pos += n
        return True

    chars = set(barcode) - set('?')

    # trivial cases
    if len(chars) in [0, 1]:
        return 1

    for num in range(len(chars), len(barcode) + 1):
        if check_len(num):
            return num

    raise RuntimeError("solution not found")


if __name__ == "__main__":
    data = Path("input/04.txt").read_text().strip()
    print("Part 1:", sum(solve(line) for line in data.split("\n")))
    print("part 2:", solve(data.replace("\n", "")))
