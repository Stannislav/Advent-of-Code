from collections import defaultdict
from pathlib import Path


def parse_instructions(data):
    instructions = defaultdict(list)  # loc: [inst, ...], inst = (verb, point, [other locs, ...])
    for line in data.strip().split("\n"):
        left, is_, right = line.partition(" is ")
        assert is_ == " is "
        if "at" in right:
            a, b = right.removeprefix("at ").split(",")
            instructions[left].append(("at", complex(int(a), int(b)), []))
        elif "from" in right:
            pt, from_, x = right.partition(" from ")
            assert from_ == " from "
            a, b = pt.split(",")
            instructions[left].append(("from", complex(int(a), int(b)), [x]))
        elif "between" in right:
            x, and_, y = right.removeprefix("between ").partition(" and ")
            assert and_ == " and "
            instructions[left].append(("between", None, [x, y]))
        else:
            raise ValueError(f"can't parse line {line!r}")

    return frozendict(instructions)


def find_pos(x, instructions):
    for (verb, point, other) in instructions[x]:
        if verb == "at":
            return point
        elif verb == "from":
            y = find_pos(other[0], instructions)
            if not y:
                continue
            return y + point
        elif verb == "between":
            y = find_pos(other[0], instructions)
            z = find_pos(other[1], instructions)
            if not (y and z):
                continue
            return (y + z) / 2
        else:
            raise ValueError(f"unknown verb: {verb!r}")
            
    return None



if __name__ == "__main__":
    data = Path("input/07.txt").read_text()
    instructions = parse_instructions(data)
    pos = find_pos("SHOVEL", instructions)
    print("Part 1:", f"{int(pos.real)},{int(pos.imag)}")
