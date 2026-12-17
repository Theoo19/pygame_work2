from .point import circle as point_circle
from .rect import circle as rect_circle

__all__ = ["point",
           "rect",
           "circle"]


def point(shape_circle, pos):
    return point_circle(pos, shape_circle)


def rect(shape_circle, shape_rect):
    return rect_circle(shape_rect, shape_circle)


def circle(shape_circle_1, shape_circle_2):
    return shape_circle_1.pos_m.distance_squared_to(shape_circle_2.pos_m) <= (shape_circle_1.radius + shape_circle_2.radius)**2


def ellipse(shape_circle, shape_ellipse):
    raise NotImplementedError


def polygon(shape_circle, shape_polygon):
    raise NotImplementedError
