from fractions import Fraction
from math import sqrt

__all__ = [
    "clamp",
    "get_aspect_ratio",
    "ellipse_eccentricity",
]


def clamp(value, min_value, max_value):
    """Clamp value between min_value and max_value"""
    return min(max_value, max(min_value, value))


def get_aspect_ratio(width, height):
    f = Fraction(width, height)
    return f.numerator, f.denominator


def ellipse_eccentricity(ellipse):
    a = ellipse.width / 2
    b = ellipse.height / 2
    return sqrt(1 - min(a, b)**2 / max(a, b)**2)
