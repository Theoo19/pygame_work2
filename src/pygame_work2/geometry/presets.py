"""Point tuples for common shapes, to use with Polygon."""
from math import pi

from . import shapes

__all__ = [
    "rect_points",
    "line_points",
    "rhombus",
    "plus",
    "regular_polygon",
    "triangle",
    "rectangle",
    "star",
]


def rect_points(point_1, point_2):
    point = point_2 - point_1

    point_list = list()
    width = int(abs(point.x))
    height = int(abs(point.y))
    for x in range(width):
        for y in range(height):
            point_list.append((x + point_1.x, y + point_1.y))
    return point_list


def line_points(point_1, point_2):
    point_list = list()
    point = point_2 - point_1

    x = point_1.x
    y = point_1.y
    dx = point.x / point.length()
    dy = point.y / point.length()

    for i in range(int(point.length())):
        point_list.append((int(x), int(y)))
        x += dx
        y += dy
    return point_list


def rhombus(width, height):
    """Create rhombus shaped point tuple.

    :type width: float
    :type height: float
    :rtype: tuple of (float, float)
    """
    return (width / 2, 0), (width, height / 2), (width / 2, height), (0, height / 2)


def plus(width, height, x_thickness, y_thickness):
    """Create plus shaped point tuple.

    :type width: float
    :type height: float
    :type x_thickness: float
    :type y_thickness: float
    :rtype: tuple of (float, float)
    """
    x1 = (width - x_thickness) / 2
    x2 = (width + x_thickness) / 2

    y1 = (height - y_thickness) / 2
    y2 = (height + y_thickness) / 2

    return (x1, 0), (x2, 0), (x2, y1), (width, y1), (width, y2), (x2, y2), (x2, height), (x1, height), (x1, y2),\
           (0, y2), (0, y1), (x1, y1)


def regular_polygon(radius, vertices):
    """Create regular polygon shaped point tuple with same length sides and same angle vertices.

    :param radius: length between centre and vertices
    :type radius: float
    :param vertices: number of vertices of regular polygon, minimal amount of 3
    :type vertices: int
    :rtype: tuple of (float, float)
    """
    d_angle = 2 * pi / vertices
    return tuple(shapes.get_dimensions(i * d_angle, radius) for i in range(vertices))


def triangle(width, height, rotation=0):
    """Create isosceles triangle shaped point tuple.

    :type width: float
    :type height: float
    :param rotation: specifies which way the top vertex is oriented
    :type rotation: int
    :rtype: tuple of (float, float)
    """
    if rotation == 0:
        return (width / 2, 0), (width, height), (0, height)
    if rotation == 1:
        return (0, 0), (width, height / 2), (0, height)
    if rotation == 2:
        return (0, 0), (width, 0), (width / 2, height)
    if rotation == 3:
        return (width, 0), (width, height), (0, height / 2)


def rectangle(width, height):
    """Create rectangle shaped point tuple.

    :type width: float
    :type height: float
    :rtype: tuple of (float, float)
    """
    return (0, 0), (width, 0), (width, height), (0, height)


def star(outer_radius, inner_radius, outer_points):
    """Create star shaped point tuple.

    :type outer_radius: float
    :type inner_radius: float
    :param outer_points: number of outside vertices (equal to number of inside vertices), minimal amount of 2
    :type outer_points: int
    :rtype: tuple of (float, float)
    """
    vertices = 2 * outer_points
    d_angle = 2 * pi / vertices
    points = list()
    for i in range(vertices):
        if i % 2 == 0:
            points.append(shapes.get_dimensions((i - 0.5) * d_angle, inner_radius))
        else:
            points.append(shapes.get_dimensions((i - 0.5) * d_angle, outer_radius))
    return tuple(points)
