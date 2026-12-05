from day05 import count, parse_op

ops = [parse_op(s) for s in "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")]


def test_count():
    assert count(ops) == 4268
