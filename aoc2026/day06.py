from collections import defaultdict, deque
from pathlib import Path


def parse_input(data):
    edges = defaultdict(set)
    for line in data.split("\n"):
        left, dash, right = line.partition("-")
        assert dash == "-"
        a = int(left)
        for b_str in right.split(","):
            b = int(b_str)
            edges[a].add(b)
            edges[b].add(a)
    return frozendict(edges)


def find_corners(edges):
    return {k for k, v in edges.items() if len(v) == 2}

def distances_from(node, edges):
    dist = {node: 0}
    q = deque((nxt, 1) for nxt in edges[node])
    while q:
        n, d = q.popleft()
        if n in dist and dist[n] <= d:
            continue
        dist[n] = d
        for nxt in edges[n]:
            q.append((nxt, d + 1))

    return dist
    
def find_centre(edges):
    corners = find_corners(edges)
    corner_distances = [distances_from(c, edges) for c in corners]
    distance_map = {n: {d[n] for d in corner_distances} for n in edges}
    for k, v in distance_map.items():
        if len(v) == 1:
            return k
    raise RuntimeError("centre not found")

def map_to_grid(edges, id1_pos, id2_pos, id3_pos):
    """
    First put edges on an arbitrary grid. Then, shift, flip, and rotate it
    to fit the coordinate contraint.

    How to map to a grid? Choose two adjacent corners and find the edge
    line that connects them. They all form a single row, which fixes their
    coordinates. All these nodes will only have one unused edge, which will
    determine the coordinates of the next row, etc.

    Example:
    
    4--9--2
    |  |  |
    1--6--5
    |  |  |
    3--8--7

    Choose corners 4 and 2, then the first row is

    4--9--2 -> coordinates (0, 0)--(0, 1)--(0, 2)

    The unused edges are:

    4--9--2
    |  |  |

    This determines the next row:

    4--9--2
    |  |  |
    1--6--5 -> coordinates (1, 0)--(1, 1)--(1, 2)

    Proceed to next row:

    4--9--2
    |  |  |
    1--6--5
    |  |  |
    3--8--7 -> coordinates (2, 0)--(2, 1)--(2, 2)

    Now shift the grid by (10, 20) to match the id=1 node's constraint (11, 20)

    (10, 20)--(10, 21)--(10, 22)
        |         |         |
    (11, 20)--(11, 21)--(11, 22)
        |         |         |
    (12, 20)--(12, 21)--(12, 22)

    Nodes id=2 and id=3 match as well, so, no rotations and reflections are needed.
    """
    return {}


if __name__ == "__main__":
    data = Path("input/06.txt").read_text().strip()
    edges = parse_input(data)
    print("Part 1:", find_centre(edges))
    grid = map_to_grid(edges, (47, 30), (29, 59), (56, 35))
    (a, b) = grid[2026]
    print("Part 2:", f"{a},{b}")
