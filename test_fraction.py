from fraction import Fraction 
import pytest


def test_init():
    f = Fraction(2, 3)
    assert f._numerator == 2
    assert f._denominator == 3

    f_neg = Fraction(-4, 2)
    assert f_neg._numerator == -4
    assert f_neg._denominator == 2

def test_integer_error():
    with pytest.raises(TypeError):
        Fraction(1.5 , 2)

    with pytest.raises(TypeError):
        Fraction(1, 2.5)

def test_invalid_denominator():
    with pytest.raises(ValueError):
        Fraction(2, -3)

    with pytest.raises(ValueError):
        Fraction(3, 0)

