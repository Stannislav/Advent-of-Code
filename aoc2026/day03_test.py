import pytest

from day03 import parse_map, count_squares, count_rotated_squares


inputs1 = """
#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

#.#.#
.....
#.#.#
.....
#.#.#

#####
#####
#####
#####
#####
""".strip().split("\n\n")
trees1 = [parse_map(i) for i in inputs1]
solutions1 = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]

inputs2 = """
#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

#.###
.##.#
##.##
.#.#.
.##.#

#######
#######
#######
#######
#######
#######
#######
""".strip().split("\n\n")
trees2 = [parse_map(i) for i in inputs2]
solutions2 = [1, 1, 1, 1, 6, 6, 5, 196]

@pytest.mark.parametrize(
    ["trees", "solution"],
    [item for item in zip(trees1, solutions1, strict=True)]
)
def test_count_squares(trees, solution):
    assert count_squares(trees) == solution



@pytest.mark.parametrize(
    ["trees", "solution"],
    [item for item in zip(trees2, solutions2, strict=True)]
)
def test_count_rotated_squares(trees, solution):
    assert count_rotated_squares(trees) == solution
