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

    # Choose two corners
    corners = sorted(find_corners(edges), reverse=True)
    c1 = corners.pop()
    c1_dist = distances_from(c1, edges)
    corners.sort(key=lambda c: c1_dist[c])
    c2 = corners[0]
    c2_dist = distances_from(c2, edges)

    # Find remaining points on the row (c1, c2). For each such point p the sum if
    # distances (c1, p) and (p, c2) is equal the distance (c1, c2)
    d = c1_dist[c2]
    first_row_nodes = {p for p in edges if c1_dist[p] + c2_dist[p] == d} - {c1, c2}

    # Save coordinates of first row
    grid = {c1: (0, 0), c2: (0, d)}
    reverse_grid = {(0, 0): c1, (0, d): c2}
    row, col = (0, 1)
    p = c1
    while first_row_nodes:
        for nxt in edges[p]:
            if nxt in first_row_nodes:
                grid[nxt] = (row, col)
                reverse_grid[(row, col)] = nxt
                col +=1
                first_row_nodes.remove(nxt)
                p = nxt
                break

    # Fill grid for remaining rows
    while len(grid) < len(edges):
        for col in range(d + 1):
            p = [x for x in edges[reverse_grid[(row, col)]] if x not in grid][0]
            grid[p] = (row + 1, col)
            reverse_grid[(row + 1, col)] = p
        row += 1

    # Fix orientation
    p1p2 = (grid[2][0] - grid[1][0], grid[2][1] - grid[1][1])
    p1p3 = (grid[3][0] - grid[1][0], grid[3][1] - grid[1][1])
    p1p2_c = (id2_pos[0] - id1_pos[0], id2_pos[1] - id1_pos[1])
    p1p3_c = (id3_pos[0] - id1_pos[0], id3_pos[1] - id1_pos[1])
    cross = (p1p2[0] * p1p3[1] - p1p2[1] * p1p3[0])
    cross_c = (p1p2_c[0] * p1p3_c[1] - p1p2_c[1] * p1p3_c[0])
    if cross != cross_c:
        grid = {p: (r, -c) for p, (r, c) in grid.items()}

    # Shift grid to match id=1 constraint
    d_row = id1_pos[0] - grid[1][0]
    d_col = id1_pos[1] - grid[1][1]
    grid = {k: (v[0] + d_row, v[1] + d_col) for k, v in grid.items()}

    # Rotate grid around node id=1 until node id=2 matches
    m = ((0, 1), (-1, 0))
    cnt = 0
    while grid[2] != id2_pos and cnt < 5:
        new_grid = {}
        for p, (r, c) in grid.items():
            r -= id1_pos[0]
            c -= id1_pos[1]
            r_rot = m[0][0] * r + m[0][1] * c
            c_rot = m[1][0] * r + m[1][1] * c
            r_rot += id1_pos[0]
            c_rot += id1_pos[1]
            new_grid[p] = (r_rot, c_rot)
        grid = new_grid
        cnt += 1

    return grid


if __name__ == "__main__":
    data = Path("input/06.txt").read_text().strip()
    edges = parse_input(data)
    print("Part 1:", find_centre(edges))
    grid = map_to_grid(edges, (47, 30), (29, 59), (56, 35))
    (a, b) = grid[2026]
    print("Part 2:", f"{a},{b}")
