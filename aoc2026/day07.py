from collections import defaultdict, deque
from itertools import pairwise
from pathlib import Path


def parse_instructions(data):
    instructions = defaultdict(list)  # loc: [inst, ...], inst = (verb, point, [other locs, ...])
    for line in data.strip().split("\n"):
        left, is_, right = line.partition(" is ")
        assert is_ == " is "
        if "at" in right:
            a, b = right.removeprefix("at ").split(",")
            instructions[left].append(("at", complex(int(a), int(b)), ()))
        elif "from" in right:
            pt, from_, x = right.partition(" from ")
            assert from_ == " from "
            a, b = pt.split(",")
            instructions[left].append(("from", complex(int(a), int(b)), (x,)))
            instructions[x].append(("from", -complex(int(a), int(b)), (left,)))
        elif "between" in right:
            x, and_, y = right.removeprefix("between ").partition(" and ")
            assert and_ == " and "
            skips = defaultdict(list)
            for loc, v in instructions.items():
                for (verb, pt, deps) in v:
                    if verb == "between" and (deps == (x, y) or deps == (y, x)):
                        skips[left].append(("from", 0, (loc,)))
                        skips[left].append(("from", 0, (left,)))
            instructions.update(skips)
            instructions[left].append(("between", None, (x, y)))
        else:
            raise ValueError(f"can't parse line {line!r}")

    # c = 0
    # for l1, val1 in instructions.items():
    #     for (v1, pt1, deps1) in val1:
    #         if v1 != "between":
    #             continue
    #         a, b = deps1
    #         for l2, val2 in instructions.items():
    #             if l1 == l2:
    #                 continue
    #             for (v2, pt2, deps2) in val2:
    #                 if v2 == "between" and (deps2 == (a, b) or deps2 == (b, a)):
    #                     c += 1
    #                     print("wow!", c)
    #                     print(f"  {l1}: {(v1, pt1, deps1)}", len(instructions[l1]))
    #                     print(f"  {l2}: {(v2, pt2, deps2)}", len(instructions[l2]))
    #                     # for l in deps1:
    #                     #     if l in instructions:
    #                     #         print(f"    {l}: {instructions[l]}")

    # Sort instructions with least dependencies first.
    for v in instructions.values():
        v.sort(key=lambda inst: len(inst[2]))
    return frozendict(instructions)


def find_pos(x, instructions):
    pos = {}

    def compute_pos(verb, point, other):
        if verb == "at":
            return point
        elif verb == "from":
            y = pos[other[0]]
            return y + point
        elif verb == "between":
            y = pos[other[0]]
            z = pos[other[1]]
            return (y + z) / 2
        else:
            raise ValueError(f"unknown verb: {verb!r}")

    # q = deque()
    # for inst in instructions[x]:
    #     q.append((x, inst))
    # while q:
    #     loc, (verb, pt, deps) = q.popleft()
    #     if loc in pos:
    #         continue
    #     if all(dep in pos for dep in deps):
    #         pos[loc] = compute_pos(verb, pt, deps)
    #         continue
    #     for dep in deps:
    #         if dep not in pos:
    #             for inst in instructions[dep]:
    #                 q.append((dep, inst))
    #     q.append((loc, (verb, pt, deps)))
    # return pos[x]
    seen = set()

    def step(loc):
        if loc in seen:
            return
        seen.add(loc)
        for (verb, pt, deps) in instructions[loc]:
            if verb == "at":
                return pt
            elif verb == "from":
                y = step(deps[0])
                if y is not None:
                    return y + pt
            elif verb == "between":
                y = step(deps[0])
                z = step(deps[1])
                if y is not None and z is not None:
                    return (y + z) / 2
            else:
                raise ValueError(f"unknown verb: {verb!r}")

    dag = {}
    on_path = set()

    def build_dag(loc):
        dag[loc] = set()
        for (_, _, deps) in instructions[loc]:
            for d in deps:
                dag[loc].add(d)
        for d in dag[loc]:
            if d not in dag:
                build_dag(d)

    def build_on_path(loc):
        on_path.add(loc)
        for (_, _, deps) in instructions[loc]:
            for d in deps:
                if d not in on_path:
                    build_on_path(d)

    build_dag(x)
    build_on_path(x)

    def get_coord(verb, pt, dep_pts):
        if verb == "at":
            return pt
        elif verb == "from":
            return dep_pts[0] + pt
        elif verb == "between":
            return (dep_pts[0] + dep_pts[1]) / 2
        else:
            raise ValueError(f"unknown verb: {verb!r}")

    pos = {}
    # Seed positions known upfront ("at")
    for loc, v in instructions.items():
        for (verb, pt, _) in v:
            if verb == "at":
                pos[loc] = pt

    last_len = -1
    while last_len != len(on_path):
        last_len = len(on_path)
        done = set()
        for loc in on_path:
            for (verb, pt, deps) in instructions[loc]:
                mapped_deps = [pos.get(d) for d in deps]
                if not any(pt is None for pt in mapped_deps):
                    pos[loc] = get_coord(verb, pt, mapped_deps)
                    done.add(loc)
                    break
        on_path -= done



    print("dag:", dag)
    print("on path:", on_path)
    print("pos:", pos)

    return pos[x]


def shift_between(a, b):
    """
    Find the shift between two points a and b if they're connected
    by a series of shifts. Useful for collapsing loops and paths.
    """
    path = [a]

    edges = {}
    links = defaultdict(set)
    for loc, rels in instructions.items():
        for (verb, pt, deps) in rels:
            if verb != "from":
                continue
            dest = deps[0]
            edges[(loc, dest)] = pt
            edges[(dest, loc)] = -pt
            links[loc].add(dest)
            links[dest].add(loc)
    

    def walk():
        last = path[-1]
        if last == b:
            return True
        for nxt in links[last]:
            if nxt in path:
                continue
            path.append(nxt)
            if walk():
                return True
            path.pop()
        return False

    if walk():
        print(path)
        return {pair[1]: edges[pair] for pair in pairwise(path)}, sum(edges[pair] for pair in pairwise(path))
    else:
        return None



if __name__ == "__main__":
    data = Path("input/07.txt").read_text()
    instructions = parse_instructions(data)
    pos = find_pos("SHOVEL", instructions)
    print("Part 1:", f"{int(pos.real)},{int(pos.imag)}")
    # pos = find_pos("X", instructions)
    # print("Part 2:", f"{int(pos.real)},{int(pos.imag)}")
    print(shift_between("X", "HBN"))
    # To do: collapse and short-circuite all loops before find_pos.
