"""Intersections between lines and polygons."""
from . import shapes

__all__ = [
    "line_line",
    "line_line2",
    "polygon_polygon",
]


def line_line(line_1, line_2):
    """Calculate if line_1 is intersecting line_2

    :type line_1: Line or Box
    :type line_2: Line or Box
    :rtype: bool
    """
    def calc_b(line, r):
        return line.y - r * line.x

    def horizontal(line, x1, dx):
        dy = line.y2 - line.y
        r = dy / dx
        b = calc_b(line, r)
        y = r * x1 + b
        return y_top < y < y_bottom

    dx_1 = line_1.x2 - line_1.x
    dx_2 = line_2.x2 - line_2.x

    if dx_1 == 0 and dx_2 == 0:
        return False

    if dx_1 == 0 or dx_2 == 0:
        y_top = max(min(line_1.y, line_1.y2), min(line_2.y, line_2.y2))
        y_bottom = min(max(line_1.y, line_1.y2), max(line_2.y, line_2.y2))
        if dx_1 == 0:
            return horizontal(line_2, line_1.x, dx_2)
        if dx_2 == 0:
            return horizontal(line_1, line_2.x, dx_1)

    dy_1 = line_1.y2 - line_1.y
    dy_2 = line_2.y2 - line_2.y
    r1 = dy_1 / dx_1
    r2 = dy_2 / dx_2
    dr = r1 - r2

    if dr == 0:
        return False

    b1 = calc_b(line_1, r1)
    b2 = calc_b(line_2, r2)
    x = round((b2 - b1) / dr)
    # y = r1 * x + b1
    x_left = max(min(line_1.x, line_1.x2), min(line_2.x, line_2.x2))
    x_right = min(max(line_1.x, line_1.x2), max(line_2.x, line_2.x2))

    return x_left < x < x_right


def line_line2(line_1, line_2):
    """Calculate if line_1 is intersecting line_2

    :type line_1: (Point, Point) or ((float, float), (float, float)) or [(float, float), (float, float)]
    :type line_2: (Point, Point) or ((float, float), (float, float)) or [(float, float), (float, float)]
    :rtype: bool
    """
    line_1 = shapes.Line.from_points(line_1[0][0], line_1[0][1], line_1[1][0], line_1[1][1])
    line_2 = shapes.Line.from_points(line_2[0][0], line_2[0][1], line_2[1][0], line_2[1][1])
    return line_line(line_1, line_2)


def polygon_polygon(pol_1, pol_2):
    """Calculate if perimeter of pol_1 is intersecting perimeter of pol_2.

    :type pol_1: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :type pol_2: Polygon or tuple of Point or list of Point or tuple of (float, float) or list of (float, float)
    :rtype: bool
    """
    pol1_p1 = pol_1[-1]
    for pol1_p2 in pol_1:
        pol2_p1 = pol_2[-1]
        for pol2_p2 in pol_2:
            if line_line2((pol1_p1, pol1_p2), (pol2_p1, pol2_p2)):
                return True
            pol2_p1 = pol2_p2
        pol1_p1 = pol1_p2

    return False
