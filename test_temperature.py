import pytest
from temperature import Temperature


def test_default_unit():
    t = Temperature(25)
    assert t.unit == "C"


def test_case_insensitive():
    t = Temperature(25, "c")
    assert t.unit == "C"
    assert Temperature(50, "f").unit == "F"
    assert Temperature(200, "k").unit == "K"


def test_read_only_attributes(): 
    t = Temperature(25, "C")

    with pytest.raises(AttributeError):
        t.value = 60

    with pytest.raises(AttributeError):
        t.unit = "K"

def test_invalid_units():
    with pytest.raises(ValueError):
        Temperature(30, "X")


def test_below_absolute_zero():
    with pytest.raises(ValueError):
        Temperature(-1, "K")

    with pytest.raises(ValueError):
        Temperature(-500, "F")

    with pytest.raises(ValueError):
        Temperature(-300, "C")
