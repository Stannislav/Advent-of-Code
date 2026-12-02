from day02 import travel, travel2


def test_travel():
    assert travel("obbvb") == 16
    assert travel("roygbv") == 11
    assert travel("vbgyor") == 30
    assert travel("vvvvvv") == 35

def test_travel2():
    assert travel2("rybryb") == 32
    assert travel2("vrvbvg") == 33
    assert travel2("groovyyoyo") == 55
    assert travel2("roygbvroygbvroygbv") == 103
