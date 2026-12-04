from pathlib import Path


def solve(barcode):
    """Find the minimal instruction length to print a barcode.

    Idea: iterate over different lengths and check whether it's a solution.
    The minimal number of instructions is the number of distinct known
    characters.

    To check if a length is a solution, start with a print pattern with
    all characters unknown ('?'). Then 'print' using this sequence and
    update the unknown sequence characters if they match up with known
    characters in the barcode. If a known character in the pattern doesn't
    match with a known character in the barcode, then it's a contradiction
    and the assumed pattern length has no solution - move on to the next
    length.

    Example: "??bg?v??" - 3 known characters

    Try pattern length 3, start with '???'

        barcode : ??bg?v??
        sequence: ???       -> update to ??b

        barcode : ??bg?v??
        sequence:    ??b   -> v and b clash, 3 is not a solution

    Try pattern length 4, start with '????'

        barcode : ??bg?v??
        sequence: ????       -> update to ??bg

        barcode : ??bg?v??
        sequence:     ????       -> update to ?vbg

        Finished printing without contradictions, therefore solution is 4.
    """

    def check_len(n):
        seq = ["?"] * n
        pos = 0
        for pos in range(0, len(barcode), n):
            for i in range(n):
                if pos + i >= len(barcode):
                    return True
                if (c := barcode[pos + i]) != "?":
                    if seq[i] == "?":
                        seq[i] = c
                    elif seq[i] != c:
                        return False
        return True

    chars = set(barcode) - set('?')
    for num in range(len(chars) or 1, len(barcode)):
        if check_len(num):
            return num

    return len(barcode)


if __name__ == "__main__":
    data = Path("input/04.txt").read_text().strip()
    print("Part 1:", sum(solve(line) for line in data.split("\n")))
    print("part 2:", solve(data.replace("\n", "")))
