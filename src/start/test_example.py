import pytest

def add(x, y):
    return x + y

def test_add():
    assert add(7, 3) == 11, "Test failed: The sum of 7 and 3 should be 10"

def test_add1():
    assert add(1, 2) == 3, "Test failed: The sum of 1 and 2 should be 3"