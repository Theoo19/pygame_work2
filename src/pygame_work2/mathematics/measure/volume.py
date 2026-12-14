from math import pi

__all__ = [
    "cuboid",
    "pyramid",
    "sphere",
    "cylinder",
    "cone",
]


def cuboid(width, height, length):
    return width * height * length


def pyramid(width, height, length):
    return width * height * length / 3


def sphere(shape_circle):
    return shape_circle.radius**3 * pi * 4 / 3


def cylinder(radius, height):
    return radius**2 * height * pi


def cone(radius, height):
    return radius**2 * height * pi / 3
