from math import pi

__all__ = [
    "rect",
    "circle",
    "ellipse",
    "polygon",
]


def rect(shape_rect):
    return 2 * shape_rect.width + 2 * shape_rect.height


def circle(shape_circle):
    return shape_circle.radius * 2 * pi


def ellipse(shape_ellipse):
    raise NotImplementedError


def polygon(shape_polygon):
    points = shape_polygon.points
    length = 0
    pol_point_1 = points[-1]
    for pol_point_2 in points:
        length += pol_point_1.distance_to(pol_point_2)
        pol_point_1 = pol_point_2
    return length
