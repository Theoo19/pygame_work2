from fractions import Fraction

__all__ = ["clamp", "get_aspect_ratio"]


def clamp(value, min_value, max_value):
    """Clamp value between min_value and max_value"""
    return min(max_value, max(min_value, value))


def get_aspect_ratio(width, height):
    f = Fraction(width, height)
    return f.numerator, f.denominator
