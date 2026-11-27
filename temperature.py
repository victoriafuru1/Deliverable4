
class Temperature:
    """Represent a temperature value in Celsius, Kelvin, or Fahrenheit."""

    TOLERANCE: float = 1e-9
    VALID_UNITS: set[str] = {"C", "K", "F"}

    def __init__(self, value: float, unit: str = "C") -> None:
        """Check temperature in Kelvin and check it is not below absolute zero."""
        unit = unit.upper()

        if unit not in self.VALID_UNITS:
            raise ValueError("Invalid temperature unit")

        if unit == "C":
            kelvin = value + 273.15
        elif unit == "F":
            kelvin = (value - 32) * (5 / 9) + 273.15
        else:
            kelvin = value

        if kelvin < -self.TOLERANCE:
            raise ValueError("The temperature cant be below absolute zero (0 Kelvin)")

        self.kelvin: float = kelvin
        self._unit: str = unit
        self._value: float = value

    @property
    def value(self) -> float:
        """Return the temperature value."""
        return self._value

    @property
    def unit(self) -> str:
        """Return the temperature unit ('C', 'K', or 'F')."""
        return self._unit

    def to_celsius(self) -> float:
        """Return the temperature converted to Celsius."""
        if self._unit == "K":
            return float(self._value - 273.15)
        elif self._unit == "F":
            return float((self._value - 32) * (5 / 9))
        else:
            return float(self._value)

    def to_fahrenheit(self) -> float:
        """Return the temperature converted to Fahrenheit."""
        if self._unit == "K":
            return float((self._value - 273.15) * (9 / 5) + 32)
        elif self._unit == "C":
            return float((self._value * (9 / 5)) + 32)
        else:
            return float(self._value)

    def to_kelvin(self) -> float:
        """Return the temperature converted to Kelvin."""
        if self._unit == "C":
            return float(self._value + 273.15)
        elif self._unit == "F":
            return float((self._value - 32) * (5 / 9) + 273.15)
        else:
            return float(self._value)
    
    def convert_to(self, target_unit: str) -> "Temperature":
        """Return a new Temperature converted to target_unit."""
        unit = target_unit.upper()

        if unit not in self.VALID_UNITS:
            raise ValueError("Invalid temperature unit")
        
        if unit == "C":
            new_value = self.to_celsius()
        elif unit == "K":
            new_value = self.to_kelvin()
        else:
            new_value = self.to_fahrenheit()

        return Temperature(new_value, unit)

    def __repr__(self) -> str:
        return f"Temperature({float(self._value)}, '{self._unit}')"

    def __str__(self) -> str:
        return f"{self._value:.2f} °{self._unit}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Temperature):
            return NotImplemented
        return abs(self.to_kelvin() - other.to_kelvin()) < self.TOLERANCE
        
    def __ne__(self, other: object) -> bool:
        if not isinstance(other, Temperature):
            return NotImplemented
        return not (self == other)
        
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() < other.to_kelvin() - self.TOLERANCE

    def __le__(self, other: object) -> bool:
        if not isinstance(other, Temperature):
            return NotImplemented
        return self < other or self == other

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() > other.to_kelvin() + self.TOLERANCE
 
    def __ge__(self, other: object) -> bool:
        if not isinstance(other, Temperature):
            return NotImplemented
        return self > other or self == other
    
