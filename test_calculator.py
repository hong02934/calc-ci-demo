import pytest
from calculator import add, subtract, multiply, divide

def test_basic_operations():
    assert add(3, 2) == 5
    assert subtract(5, 2) == 3
    assert multiply(4, 3) == 12
    assert divide(10, 2) == 5

def test_negative_numbers():
    # 測試負數加減
    assert add(-3, -2) == -5
    assert add(-5, 3) == -2
    assert subtract(-5, -2) == -3
    assert subtract(2, -3) == 5

def test_divide_by_zero():
    # 測試除以 0 是否正確拋出例外
    with pytest.raises(ValueError):
        divide(10, 0)
