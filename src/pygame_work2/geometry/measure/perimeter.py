from math import pi, sqrt

__all__ = [
    "rect",
    "circle",
    "ellipse",
    "polygon",
]


def rect(shape_rect):
    return 2 * shape_rect.width + 2 * shape_rect.height


def circle(shape_circle):
    return 2 * pi * shape_circle.radius


def ellipse(shape_ellipse):
    a = shape_ellipse.radius_x
    b = shape_ellipse.radius_y
    h = ((a - b) / (a + b))**2
    return pi * (a + b) * (1 + 3 * h / (10 + sqrt(4 - 3 * h)))


def polygon(shape_polygon):
    points = shape_polygon.points
    length = 0
    pol_point_1 = points[-1]
    for pol_point_2 in points:
        length += pol_point_1.distance_to(pol_point_2)
        pol_point_1 = pol_point_2
    return length
