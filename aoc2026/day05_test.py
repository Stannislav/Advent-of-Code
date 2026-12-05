from day05 import count, parse_op

ops = [parse_op(s) for s in "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")]


def test_part1():
    assert count(ops, max_iter=3) == 4268


def test_part2():
    assert count(ops) == 35332647
