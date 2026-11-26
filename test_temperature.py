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

def test_conversions_from_celsius():
    t_absolute_zero = Temperature(-273.15, "C")
    assert t_absolute_zero.to_kelvin() == pytest.approx(0.0, abs=Temperature.tolerance)
    assert t_absolute_zero.to_fahrenheit() == pytest.approx(-459.67, abs=Temperature.tolerance)

    c_and_f_crossover_temp = Temperature(-40, "C")
    assert c_and_f_crossover_temp.to_fahrenheit() == pytest.approx(-40.0, abs=Temperature.tolerance)
    assert c_and_f_crossover_temp.to_kelvin() == pytest.approx(233.15, abs=Temperature.tolerance)


def test_conversions_from_fahrenheit(): 
    t_freeze = Temperature(32, "F")
    assert t_freeze.to_celsius() == pytest.approx(0.0 , abs=Temperature.tolerance)
    assert t_freeze.to_kelvin() == pytest.approx(273.15, abs=Temperature.tolerance)

    t_body = Temperature(98.6, "F")
    assert t_body.to_celsius() == pytest.approx(37.0, abs=Temperature.tolerance)
    assert t_body.to_kelvin() == pytest.approx(310.15, abs=Temperature.tolerance)

def test_conversions_from_kelvin():
    t_boling_water = Temperature(373.15, "K")
    assert t_boling_water.to_celsius() == pytest.approx(100.0, abs=Temperature.tolerance)
    assert t_boling_water.to_fahrenheit() == pytest.approx(212.0, abs=Temperature.tolerance)

def test_round_trip_conversion():
    t_start = Temperature(35.5, "C")
    t_stop = t_start.convert_to("F").convert_to("K").convert_to("C")
    assert isinstance(t_stop, Temperature)
    assert t_stop.unit == "C"
    assert t_stop.value == pytest.approx(35.5, abs=Temperature.tolerance)
    assert t_stop is not t_start
    