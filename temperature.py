
class Temperature:
    tolerance = 1e-9
    valid_units = {"C", "K", "F"}


def __init__(self, value, unit):

    if unit not in self.valid_units:
        raise ValueError("Invalid temperature unit")

    if unit == "C":
        kelvin = value + 273.15
    elif unit == "F":
        kelvin = (value - 32) * (5 / 9) + 273.15
    else:
        kelvin = value

    if kelvin < -self.tolerance:
        raise ValueError("The temperature cant be below absolute zero (0 Kelvin)")

    self.kelvin = kelvin 
    

