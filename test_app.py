from app import add, multiply

def test_add():
    assert add(5, 5) == 10

def test_multiply():
    assert multiply(5, 5) == 25