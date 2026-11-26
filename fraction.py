

class Fraction:
    
    def __init__(self, numerator, denominator):
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError ("The numerator and denominator needs to be intergers")

        if denominator < 1:
            raise ValueError("The denominator needs to be bigger than 1")

        self._numerator = numerator 
        self._denominator = denominator


    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator == other._numerator * self._denominator


    def __ne__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return not (self == other)


    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator < other._numerator * self._denominator


    def __le__(self, other): 
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator <= other._numerator * self._denominator


    def __gt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator > other._numerator * self._denominator


    def __ge__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator >= other._numerator * self._denominator


    def __repr__(self):
        return f"Fraction ({self._numerator}, {self._denominator})"


    def __str__(self):
        return f"{self._numerator}/{self._denominator}"


    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._numerator, self._denominator * other._denominator)

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        new_numerator = (self._numerator * other._denominator) + (other._numerator * self._denominator)
        new_denominator = self._denominator * other._denominator
        return Fraction(new_numerator, new_denominator)


