"""Perimeter, area and volume calculations."""
from math import pi

from . import collision, geometry, intersect

__all__ = [
    "rect_perimeter",
    "circle_perimeter",
    "ellipse_perimeter",
    "polygon_perimeter",
    "rect_area",
    "circle_area",
    "ellipse_area",
    "triangle_area",
    "polygon_area",
    "cuboid_volume",
    "pyramid_volume",
    "sphere_volume",
    "cylinder_volume",
    "cone_volume",
]


# Perimeter
def rect_perimeter(rect):
    """Calculate perimeter of rect.

    :type rect: Box
    :rtype: float
    """
    return 2 * rect.width + 2 * rect.height


def circle_perimeter(circle):
    """Calculate perimeter of circle.

    :type circle: Circle
    :rtype: float
    """
    return circle.radius * 2 * pi


def ellipse_perimeter(ellipse):
    pass


def polygon_perimeter(polygon):
    """Calculate perimeter of polygon.

    :type polygon: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :rtype: float
    """
    length = 0
    p1 = polygon[-1]
    for i in range(len(polygon)):
        p2 = polygon[i]
        length += geometry.distance(p1, p2)
        p1 = p2
    return length


# Area
def rect_area(rect):
    """Calculate area of rect.

    :type rect: Box
    :rtype: float
    """
    return rect.width * rect.height


def circle_area(circle):
    """Calculate area of circle.

    :type circle: Circle
    :rtype: float
    """
    return circle.radius**2 * pi


def ellipse_area(ellipse):
    """Calculate area of ellipse.

    :type ellipse: Ellipse or Box
    :rtype: float
    """
    return ellipse.width * ellipse.height * pi


def triangle_area(polygon):
    """Calculate area of any triangle.

    :param polygon: any object with 3 points
    :type polygon: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :rtype: float
    """
    x1, y1 = polygon[0]
    x2, y2 = polygon[1]
    x3, y3 = polygon[2]
    return abs(x1 * (y2 - y3) - x2 * (y1 - y3) + x3 * (y1 - y2)) / 2


def polygon_area(polygon):
    """Calculate area of any polygon.

    If the polygon self-intersects, an alternative algorithm is used. However this is very slow and should be
    updated soon.

    :type polygon: Polygon
    :rtype: float
    """
    if intersect.polygon_polygon(polygon, polygon):
        # TODO: this function is slow. Is this fixable?
        print("Warning: current algorithm doesn't work for self-intersecting polygons")
        area = 0
        for x in range(int(polygon.x), int(polygon.x2 + 1)):
            for y in range(int(polygon.y), int(polygon.y2 + 1)):
                if collision.polygon_point(polygon, (x, y)):
                    area += 1
        return area

    area = 0
    p1 = polygon[-1]
    for i in range(len(polygon)):
        p2 = polygon[i]
        area += p1.x * p2.y - p1.y * p2.x
        p1 = p2

    return abs(area) / 2


# Volume
def cuboid_volume(width, height, length):
    """Calculate volume of cuboid.

    :param width: length along x-axis
    :type width: float
    :param height: length along y-axis
    :type height: float
    :param length: length along z-axis
    :type length: float
    :return: volume
    :rtype: float
    """
    return width * height * length


def pyramid_volume(width, height, length):
    """Calculate volume of cuboid.

    :param width: length along x-axis
    :type width: float
    :param height: length along y-axis
    :type height: float
    :param length: length along z-axis
    :type length: float
    :return: volume
    :rtype: float
    """
    return width * height * length / 3


def sphere_volume(circle):
    """Calculate volume of sphere.

    :param circle: object with "radius" attribute
    :type circle:
    :return: volume
    :rtype: float
    """
    return circle.radius**3 * pi * 4 / 3


def cylinder_volume(radius, height):
    """Calculate volume of cylinder.

    :param radius: radius of base circle
    :type radius: float
    :param height: height of cylinder
    :type height: float
    :return: volume
    :rtype: float
    """
    return radius**2 * height * pi


def cone_volume(radius, height):
    """Calculate volume of cone.

    :param radius: radius of base circle
    :type radius: float
    :param height: height of cone
    :type height: float
    :return: volume
    :rtype: float
    """
    return radius**2 * height * pi / 3
