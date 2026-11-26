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

def test_eq_comparisons():
    assert Temperature(98.6, "F") == Temperature(37.0, "C")
    assert Temperature(37.0, "C") == Temperature(310.15, "K")
    assert Temperature(100.0, "C") != Temperature(200.0, "F")
    assert not Temperature(100.0, "C") == Temperature(200,"F")

def test_ordering_comparisons():
    cold = Temperature(-5, "C")
    hot = Temperature(105, "F")
    assert cold < hot 
    assert cold <= hot 
    assert hot > cold 
    assert hot >= cold 
    assert not cold > hot 

    temp1 = Temperature(0, "C")
    temp2 = Temperature(273.15, "K")

    assert temp1 <= temp2
    assert temp1 >= temp2
    assert not temp1 < temp2 
    assert not temp1 > temp2

def test_output_str():
    t_c = Temperature(30, "C")
    assert str(t_c) == "30.00 °C"

    t_k = Temperature(45.5, "K")
    assert str(t_k) == "45.50 °K"

    t_f = Temperature(105.366, "F")
    assert str(t_f) == "105.37 °F"



def test_output_repr():
    t_c = Temperature(100, "C")
    assert repr(t_c) == "Temperature(100.0, 'C')"

    t_k = Temperature(10, "K")
    assert repr(t_k) == "Temperature(10.0, 'K')"

    t_f = Temperature(1000, "F")
    assert repr(t_f) == "Temperature(1000.0, 'F')"

