"""Tests for the Fraction class."""

import pytest

from fraction import Fraction


def test_init() -> None:
    """Verify"""
    f = Fraction(2, 3)
    assert f._numerator == 2
    assert f._denominator == 3

    f_neg = Fraction(-4, 2)
    assert f_neg._numerator == -4
    assert f_neg._denominator == 2


def test_integer_error() -> None:
    """Verify non integer values raises TypeError."""
    with pytest.raises(TypeError):
        Fraction(1.5, 2)

    with pytest.raises(TypeError):
        Fraction(1, 2.5)


def test_invalid_denominator() -> None:
    """Verify invalid value in denominator raises ValueError."""
    with pytest.raises(ValueError):
        Fraction(2, -3)

    with pytest.raises(ValueError):
        Fraction(3, 0)


def test_eq_comparisons() -> None:
    """Verify equality comparisons across units."""
    assert Fraction(4, 2) == Fraction(2, 1)
    assert Fraction(-6, 8) == Fraction(-3, 4)
    assert Fraction(8, 10) != Fraction(4, 10)
    assert not (Fraction(8, 10) == Fraction(4, 10))


def test_ordering_comparisons() -> None:
    """Verify ordering comparisons"""
    bigger = Fraction(20, 1)
    smaller = Fraction(5, 2)
    assert smaller < bigger
    assert smaller <= bigger
    assert bigger > smaller
    assert bigger >= smaller
    assert not (smaller > bigger)

    f1 = Fraction(1, 2)
    f2 = Fraction(2, 4)
    assert f1 <= f2
    assert f1 >= f2

    f_neg = Fraction(-2, 4)
    assert f1 > f_neg
    assert not (f1 < f_neg)


def test_repr() -> None:
    """Verify repr output matches code."""
    f1 = Fraction(100, 5)
    assert repr(f1) == "Fraction(100, 5)"

    f2 = Fraction(- 5, 4)
    assert repr(f2) == "Fraction(-5, 4)"


def test_str() -> None:
    """Verify str format return Fraction as 'numerator/denominator'."""
    f1 = Fraction(4, 2)
    assert str(f1) == "4/2"

    f2 = Fraction(-5, 3)
    assert str(f2) == "-5/3"


def test_mul() -> None:
    """Verify multiplication with fractions."""
    f1 = Fraction(1, 2)
    f2 = Fraction(2, 4)
    assert f1 * f2 == Fraction(2, 8)

    f3 = Fraction(-4, 3)
    f4 = Fraction(-2, 1)
    assert f3 * f4 == Fraction(8, 3)
    assert f1 * f3 == Fraction(-4, 6)

    f5 = Fraction(0, 2)
    assert f5 * f4 == Fraction(0, 2)

    with pytest.raises(TypeError):
        f1 * 2


def test_add() -> None:
    """Verify addition with fractions."""
    f1 = Fraction(1, 2)
    f2 = Fraction(3, 2)
    assert f1 + f2 == Fraction(4, 2)
    assert f1 + Fraction(0, 2) == Fraction(1, 2)

    f3 = Fraction(5, 3)
    assert f1 + f3 == Fraction(13, 6)

    f4 = Fraction(-2, 2)
    assert f1 + f4 == Fraction(-1, 2)

    with pytest.raises(TypeError):
        f1 + 1
