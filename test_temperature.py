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
    t = Temperature(25,"C")

    with pytest.raises(AttributeError):
        t.value = 60

    with pytest.raises(AttributeError):
        t.unit = "K"