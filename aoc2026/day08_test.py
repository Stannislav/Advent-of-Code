from day08 import parse_data, generate, OFFSET


data = """
Seed: abcde
Password start: 60
Password length: 8
"""

def test_parse_data():
    assert parse_data(data) == ("abcde", 60, 8)


def test_generate():
    seed, start, length = parse_data(data)
    assert generate(seed, start, length) == "dceacbed"


def test_generate_long():
    seed, start, length = parse_data(data)
    assert generate(seed, start + OFFSET, length) == "edebcaac"
