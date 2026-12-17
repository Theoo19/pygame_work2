from .point import rect as point_rect

__all__ = ["point",
           "rect"]


def point(shape_rect, pos):
    return point_rect(pos, shape_rect)


def rect(shape_rect_1, shape_rect_2):
    x_test = shape_rect_1.x < shape_rect_2.x2 and shape_rect_1.x2 > shape_rect_2.x
    y_test = shape_rect_1.y < shape_rect_2.y2 and shape_rect_1.y2 > shape_rect_2.y
    return x_test and y_test


def circle(shape_rect, shape_circle):
    raise NotImplementedError


def ellipse(shape_rect, shape_ellipse):
    raise NotImplementedError


def polygon(shape_rect, shape_polygon):
    raise NotImplementedError


def surface(shape_rect, shape_surface):
    raise NotImplementedError
