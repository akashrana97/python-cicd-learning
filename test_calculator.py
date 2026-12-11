from calculator import add, subtract, multiply, division, power


def test_add():
    assert add(10, 5) == 15


def test_subtract():
    assert subtract(10, 5) == 5


def test_multiply():
    assert multiply(10, 5) == 50

def test_division():
    assert division(10,5) == 2
    
def test_power():
    assert power(2,3) == 8