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


if __name__ == "__main__":
    data = Path("input/06.txt").read_text().strip()
    edges = parse_input(data)
    print("Part 1:", find_centre(edges))
