from day06 import parse_input, find_centre, find_corners, map_to_grid

data = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()
edges = parse_input(data)


def test_find_corners():
    assert find_corners(edges) == {2, 3, 4, 7}

def test_find_centre():
    assert find_centre(edges) == 6

def test_map_to_grid():
    grid = map_to_grid(edges, (11, 20), (10, 22), (12, 20))
    assert grid[7] == (12, 22)
