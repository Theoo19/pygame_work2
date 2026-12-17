from .. import intersect
from .point import polygon as point_polygon
from .rect import rect as rect_rect

__all__ = ["polygon"]


def point(shape_polygon, pos):
    raise NotImplementedError


def rect(shape_polygon, shape_rect):
    raise NotImplementedError


def circle(shape_polygon, shape_circle):
    raise NotImplementedError


def ellipse(shape_polygon, shape_ellipse):
    raise NotImplementedError


def polygon(shape_polygon_1, shape_polygon_2):
    if not rect_rect(shape_polygon_1, shape_polygon_2):
        return False

    if intersect.polygon.polygon(shape_polygon_1, shape_polygon_2):
        return True

    for p1 in shape_polygon_1:
        if point_polygon(shape_polygon_2, p1):
            return True
    for p2 in shape_polygon_2:
        if point_polygon(shape_polygon_1, p2):
            return True

    return False
