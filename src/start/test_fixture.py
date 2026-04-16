import pytest

class Calculator:
    def add(self, a, b):
        return a + b
    
    def multiply(self, a, b):
        return a * b

# fixture
@pytest.fixture
def calc():
    return Calculator()

# test dùng fixture
def test_add(calc):
    assert calc.add(1, 2) == 3

def test_multiply(calc):
    assert calc.multiply(2, 3) == 6