"""Vector and point calculations."""
from fractions import Fraction
from math import atan2, cos, pi, sin, sqrt

from . import shapes

__all__ = [
    "get_point",
    "get_rect",
    "get_points_avg",
    "distance",
    "distance_squared",
    "angle",
    "rotate_along_origin",
    "get_dimensions",
    "get_dimensions2",
    "gradient",
    "rect_points",
    "line_points",
    "dot_product",
    "ellipse_eccentricity",
    "get_aspect_ratio",
]


def get_point(point):
    """Extract point from Point object or iterable.

    :type point: Point or (float, float)
    :return: x, y
    :rtype: (float, float)
    """
    if hasattr(point, "x") and hasattr(point, "y"):
        return point.x, point.y
    return point[0], point[1]


def get_rect(rect):
    """Extract rect from Box object or iterable.

    :type rect: Box or tuple of (float, float, float, float) or list of (float, float, float, float)
    :return: x, y, x2, y2
    :rtype: (float, float, float, float)
    """
    if hasattr(rect, "x") and hasattr(rect, "y") and hasattr(rect, "x2") and hasattr(rect, "y2"):
        return rect.x, rect.y, rect.x2, rect.y2
    return rect[0], rect[1], rect[2], rect[3]


def get_points_avg(points):
    """Calculate average x- and y-coordinate based on point list.

    :type points: Polygon or list of Point or tuple of Point or list of (float, float) or tuple of (float, float)
    :rtype: Point
    """
    xm = sum(p[0] for p in points) / len(points)
    ym = sum(p[1] for p in points) / len(points)
    return shapes.Point(xm, ym)


def distance(point_1, point_2):
    """Calculate distance between two points.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :rtype: float
    """
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def distance_squared(point_1, point_2):
    """Calculate squared distance between two points.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :rtype: float
    """
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)
    return (x1 - x2) ** 2 + (y1 - y2) ** 2


def angle(point_1, point_2):
    """Calculate angle in radians between two points.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :rtype: float
    """
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)
    return atan2(-(y2 - y1), (x2 - x1))


def rotate_along_origin(point, angle):
    """Calculate rotation of point around (0, 0) using angle in radians.

    :type point: Point or (float, float)
    :type angle: float
    :rtype: Point
    """
    x1, y1 = get_point(point)
    x2 = x1 * cos(angle) - y1 * sin(angle)
    y2 = y1 * cos(angle) + x1 * sin(angle)
    return shapes.Point(x2, y2)


def get_dimensions(angle, length):
    """Calculate width, height of line with angle in radians and length.

    :type angle: float
    :type length: float
    :return: width and height of line
    :rtype: (float, float)
    """
    if angle > 2 * pi:
        angle = angle - 2 * pi
    angle = -angle
    width = cos(angle) * length
    height = sin(angle) * length
    return width, height


def get_dimensions2(point_1, point_2, length=1, dist=None):
    """Calculate width, height of line between two points with length multiplier.
    TODO: what is length?
    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :param length: length multiplier for new width, height
    :type length: float
    :param dist: distance between point_1 and point_2
    :type dist: float or None
    :return: width and height
    :rtype: (float, float)
    """
    if dist is None:
        dist = distance(point_1, point_2)
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)
    width = length * (x2 - x1) / dist
    height = length * (y2 - y1) / dist
    return width, height


def gradient(point_1, point_2):
    """Calculate gradient coefficient between two points.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :rtype: float
    """
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)
    return (y2 - y1) / (x2 - x1)


def rect_points(point_1, point_2):
    """Calculate all the points within a given rectangle.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :return: points of a given rectangle.
    :rtype: list of (float, float)
    """
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)

    point_list = list()
    width = int(abs(x2 - x1))
    height = int(abs(y2 - y1))
    for x in range(width):
        for y in range(height):
            point_list.append((x + x1, y + y1))
    return point_list


def line_points(point_1, point_2):
    """Calculate all the points of a given line.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :rtype: list of (float, float)
    """
    x1, y1 = get_point(point_1)
    x2, y2 = get_point(point_2)

    point_list = list()
    width = x2 - x1
    height = y2 - y1
    length = sqrt(width ** 2 + height ** 2)
    dx = width / length
    dy = height / length

    x = x1
    y = y1

    for i in range(int(length)):
        point_list.append((int(x), int(y)))
        x += dx
        y += dy
    return point_list


def dot_product(vector_1, vector_2):
    """Calculate dot product of two vectors.

    :type vector_1: Point or (float, float)
    :type vector_2: Point or (float, float)
    :rtype: float
    """
    x1, y1 = get_point(vector_1)
    x2, y2 = get_point(vector_2)
    return x1 * x2 + y1 * y2


def ellipse_eccentricity(ellipse):
    """Calculate eccentricity of an ellipse.

    :type ellipse: Ellipse
    :rtype: float
    """
    a = ellipse.width / 2
    b = ellipse.height / 2
    return sqrt(1 - min(a, b)**2 / max(a, b)**2)


def get_aspect_ratio(width, height):
    """Calculate aspect ratio from width and height.

    :type width: int
    :type height: int
    :rtype: (int, int)
    """
    f = Fraction(width, height)
    return f.numerator, f.denominator
