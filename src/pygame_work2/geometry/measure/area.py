from math import pi
from pygame import Vector2

from .. import collide, intersect

__all__ = [
    "rect",
    "circle",
    "ellipse",
    "triangle",
    "polygon",
]


def rect(shape_rect):
    return shape_rect.width * shape_rect.height


def circle(shape_circle):
    return shape_circle.radius**2 * pi


def ellipse(shape_ellipse):
    return shape_ellipse.radius_x * shape_ellipse.radius_y * pi


def triangle(shape_polygon):
    (x1, y1), (x2, y2), (x3, y3) = shape_polygon.points[:3]
    return abs(x1 * (y2 - y3) - x2 * (y1 - y3) + x3 * (y1 - y2)) / 2


def polygon(shape_polygon):
    points = shape_polygon.points

    if intersect.polygon.polygon(shape_polygon, shape_polygon):
        print("Warning: current algorithm doesn't work for self-intersecting polygons")
        area = 0
        for x in range(int(shape_polygon.x), int(shape_polygon.x2 + 1)):
            for y in range(int(shape_polygon.y), int(shape_polygon.y2 + 1)):
                if collide.point.polygon(Vector2(x, y), shape_polygon):
                    area += 1
        return area

    area = 0
    pol_point_1 = points[-1]
    for pol_point_2 in points:
        area += pol_point_1.x * pol_point_2.y - pol_point_1.y * pol_point_2.x
        pol_point_1 = pol_point_2
    return abs(area) / 2
