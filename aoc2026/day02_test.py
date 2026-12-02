from day02 import travel

def test_travel():
    assert travel("obbvb") == 16
    assert travel("roygbv") == 11
    assert travel("vbgyor") == 30
    assert travel("vvvvvv") == 35
