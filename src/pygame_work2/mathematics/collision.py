"""Collision detection between points, shapes and surfaces."""
from math import pi

from . import geometry, intersect

__all__ = [
    "point_point",
    "rect_point",
    "circle_point",
    "polygon_point",
    "surface_point",
    "rect_rect",
    "rect_circle",
    "rect_polygon",
    "rect_surface",
    "circle_circle",
    "circle_polygon",
    "circle_surface",
    "polygon_polygon",
    "polygon_surface",
    "surface_surface",
    "between_angles",
    "between_width",
    "between_height",
]


# Point based collisions
def point_point(point_1, point_2):
    """Calculate if two points are the same.

    :type point_1: Point or (float, float)
    :type point_2: Point or (float, float)
    :rtype: bool
    """
    x1, y1 = geometry.get_point(point_1)
    x2, y2 = geometry.get_point(point_2)
    return x1 == x2 and y1 == y2


def shape_point(shape, point):
    raise NotImplementedError


def rect_point(rect, point):
    """Calculate if point is in rect.

    :type rect: Box or tuple of (float, float, float, float) or list of (float, float, float, float)
    :type point: Point or (float, float)
    :rtype: bool
    """
    x, y = geometry.get_point(point)
    rx, ry, rx2, ry2 = geometry.get_rect(rect)
    return rx < x < rx2 and ry < y < ry2


def circle_point(circle, point):
    """Calculate if point is in circle.

    :type circle: Circle
    :type point: Point or (float, float)
    :rtype: bool
    """
    if not rect_point(circle, point):
        return False
    return geometry.distance_squared(point, (circle.xm, circle.ym)) < circle.radius ** 2


def ellipse_point(ellipse, point):
    raise NotImplementedError


def polygon_point(polygon, point):
    """Calculate if point is in polygon.

    :type polygon: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :type point: Point or (float, float)
    :rtype: bool
    """
    if not rect_point(polygon, point):
        return False

    point_x, point_y = geometry.get_point(point)
    x_right = 0
    p1 = polygon[-1]
    for i in range(len(polygon)):
        p2 = polygon[i]

        min_y = min(p1.y, p2.y)
        max_y = max(p1.y, p2.y)

        if min_y <= point_y < max_y:
            if p1.x != p2.x:
                gradient = geometry.gradient(p1, p2)
                x = (point_y - p1.y) / gradient + p1.x
            else:
                x = p1.x
            if x > point_x:
                x_right += 1
        p1 = p2

    return x_right % 2 == 1


def surface_point(surface_rect, point):
    """Calculate if point is in surface. This method is pixel perfect.

    :param surface_rect: object inheriting from Box and Surface class
    :type point: Point or (float, float)
    :rtype: bool
    """
    if not rect_point(surface_rect, point):
        return False

    x = int(point.x - surface_rect.x)
    y = int(point.y - surface_rect.y)
    color = surface_rect.get_at((x, y))

    return color.a != 0


# Box based collisions
def rect_rect(rect_1, rect_2):
    """Calculate if rect_1 is in rect_2

    :type rect_1: Box or tuple of (float, float, float, float) or list of (float, float, float, float)
    :type rect_2: Box or tuple of (float, float, float, float) or list of (float, float, float, float)
    :rtype: bool
    """
    return rect_1.x < rect_2.x2 and rect_1.x2 > rect_2.x and rect_1.y < rect_2.y2 and rect_1.y2 > rect_2.y


def rect_circle(rect, circle):
    pass


def rect_polygon(rect, polygon):
    pass


def rect_surface(rect, surface):
    pass


# Circle based collisions
def circle_circle(circle_1, circle_2):
    """Calculate if circle_1 in circle_2

    :type circle_1: Circle
    :type circle_2: Circle
    :rtype: bool
    """
    distance_squared = geometry.distance_squared(circle_1.get_middle_pos(), circle_2.get_middle_pos())
    return distance_squared < (circle_1.radius + circle_2.radius)**2


def circle_polygon(circle, polygon):
    pass


def circle_surface(circle, surface):
    pass


# Polygon based collisions
def polygon_polygon(pol_1, pol_2):
    """Calculate if pol_1 is in pol_2.

    :type pol_1: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :type pol_2: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :rtype: bool
    """
    if not rect_rect(pol_1, pol_2):
        return False

    if intersect.polygon_polygon(pol_1, pol_2):
        return True

    for p1 in pol_1:
        if polygon_point(pol_2, p1):
            return True
    for p2 in pol_2:
        if polygon_point(pol_1, p2):
            return True

    return False


def polygon_surface(polygon, surface):
    pass


# Surface based collisions
def surface_surface(surface_1, surface_2):
    pass


def between_angles(side_1, side_2, angle):
    """Calculate if angle is between two side angles.

    :param side_1: angle 1 in radians
    :type side_1: float
    :param side_2: angle 2 in radians
    :type side_2: float
    :param angle: angle in radians
    :type angle: float
    :rtype: bool
    """
    angle_a = max(side_1, side_2)
    angle_b = min(side_1, side_2)

    if (side_1 >= 0 and side_2 >= 0) or (side_1 <= 0 and side_2 <= 0) or angle_a - angle_b < pi:
        return angle_b < angle < angle_a
    return angle_b > angle or angle_a < angle


def between_width(shape, width_1, width_2):
    """Calculate if shape is between widths.

    :type shape: Box
    :param width_1: left width
    :type width_1: float
    :param width_2: right width
    :type width_2: float
    :rtype: bool
    """
    return width_1 < shape.x < width_2 - shape.width


def between_height(shape, height_1, height_2):
    """Calculate if shape is between heights.

    :type shape: Box
    :param height_1: top height
    :type height_1: float
    :param height_2: bottom height
    :type height_2: float
    :rtype: bool
    """
    return height_1 < shape.y < height_2 - shape.height
