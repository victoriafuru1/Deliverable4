

class Fraction:
    def __init__(self, numerator, denominator):
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError ("The numerator and denominator needs to be intergers")

        if denominator < 1:
            raise ValueError("The denominator needs to be bigger than 1")

        self._numerator = numerator 
        self._denominator = denominator


