from day07 import find_pos, parse_instructions

data = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
instructions = parse_instructions(data)

def test_find_pos():

    assert find_pos("SHOVEL", instructions) == 10185 + 13797j
