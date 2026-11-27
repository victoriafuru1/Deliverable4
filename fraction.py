
class Fraction:
    """Fraction with an integer numerator and denominator."""

    def __init__(self, numerator: int, denominator: int) -> None:
        """Initialise Fraction for valid numerator and denominator."""
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError("The numerator and denominator needs to be integers")

        if denominator < 1:
            raise ValueError("The denominator needs to be strictly positive (>0)")

        self._numerator: int = numerator
        self._denominator: int = denominator

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator == other._numerator * self._denominator

    def __ne__(self, other: object) -> bool:
        if not isinstance(other, Fraction):
            return NotImplemented
        return not (self == other)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator < other._numerator * self._denominator

    def __le__(self, other: object) -> bool:
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator <= other._numerator * self._denominator

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator > other._numerator * self._denominator

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator >= other._numerator * self._denominator

    def __repr__(self) -> str:
        return f"Fraction({self._numerator}, {self._denominator})"

    def __str__(self) -> str:
        return f"{self._numerator}/{self._denominator}"

    def __mul__(self, other: "Fraction") -> "Fraction":
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._numerator, self._denominator * other._denominator)

    def __add__(self, other: "Fraction") -> "Fraction":
        if not isinstance(other, Fraction):
            return NotImplemented
        new_numerator = (self._numerator * other._denominator) + (other._numerator * self._denominator)
        new_denominator = self._denominator * other._denominator
        return Fraction(new_numerator, new_denominator)

