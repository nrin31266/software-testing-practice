import pytest

def add(x, y):
    return x + y

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (7, 3, 10),
    (0, 0, 0),
])
def test_add(a, b, expected):
    assert add(a, b) == expected, f"Test failed: The sum of {a} and {b} should be {expected}"