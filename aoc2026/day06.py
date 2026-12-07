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

def map_to_grid(edges, pos1, pos2, pos3):
    """
    First put edges on an arbitrary grid. If the orientation given
    by the (p1, p2, p3) points is reversed, then mirror the grid. Shift
    the grid so that p1 matches, then rotate around p1 until p2 matches.
    Because the orientation matches, p3 should be automatically correct.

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

    The orientation is already correct, so no mirrorring is needed.

    Now shift the grid by (10, 20) to match the node 1 constraint (11, 20):

    (10, 20)--(10, 21)--(10, 22)
        |         |         |
    (11, 20)--(11, 21)--(11, 22)
        |         |         |
    (12, 20)--(12, 21)--(12, 22)

    Nodes 2 and 3 match as well, so, no rotation is needed.
    """

    # Choose two corners
    corners = find_corners(edges)
    c1 = corners.pop()
    c1_dist = distances_from(c1, edges)
    c2 = min(corners, key=lambda c: c1_dist[c])
    c2_dist = distances_from(c2, edges)

    # Find remaining points on the row (c1, c2). For each such point p the sum of
    # distances (c1, p) and (p, c2) is equal the distance (c1, c2)
    width = c1_dist[c2]
    first_row_nodes = {p for p in edges if c1_dist[p] + c2_dist[p] == width}

    # Find coordinates of the first row
    p = c1
    pos = 0
    grid = {p: pos}
    reverse_grid = {pos: p}
    first_row_nodes.remove(p)
    while first_row_nodes:
        p = next(n for n in edges[p] if n in first_row_nodes)
        first_row_nodes.remove(p)
        pos += 1j
        grid[p] = pos
        reverse_grid[pos] = p

    # Fill grid for remaining rows. Pos walks the last known row, nxt are
    # the nodes connected to it by the only unused edges.
    while len(grid) < len(edges):
        pos = pos.real
        while pos.imag <= width:
            nxt = next(x for x in edges[reverse_grid[pos]] if x not in grid)
            grid[nxt] = pos + 1
            reverse_grid[pos + 1] = nxt
            pos += 1j
        pos += 1

    # Fix orientation: cross product of vectors (c1, c2) and (c1, c3)
    # projected onto a unit vector must match.
    def cross(c1, c2, c3):
        v1 = c2 - c1
        v2 = c3 - c1
        return v1.real * v2.imag - v1.imag * v2.real

    if cross(grid[1], grid[2], grid[3]) != cross(pos1, pos2, pos3):
        grid = {n: pos.conjugate() for n, pos in grid.items()}

    # Shift grid to match node 1 constraint
    trans = pos1 - grid[1]
    grid = {n: pos + trans for n, pos in grid.items()}

    # Rotate grid around node 1 until node 2 matches
    while grid[2] != pos2:
        grid = {n: (pos - pos1) * 1j + pos1 for n, pos in grid.items()}

    return grid


if __name__ == "__main__":
    data = Path("input/06.txt").read_text().strip()
    edges = parse_input(data)
    print("Part 1:", find_centre(edges))
    grid = map_to_grid(edges, 47 + 30j, 29 + 59j, 56 + 35j)
    pos = grid[2026]
    print("Part 2:", f"{int(pos.real)},{int(pos.imag)}")
