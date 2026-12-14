from .. import geometry
from .line import line as line_line

__all__ = ["polygon"]


def polygon(shape_polygon_1, shape_polygon_2):
    points_1 = shape_polygon_1.points
    points_2 = shape_polygon_2.points

    pol1_p1 = points_1[-1]
    for pol1_p2 in points_1:
        pol2_p1 = points_2[-1]
        for pol2_p2 in points_2:
            edge_1 = geometry.Line(*pol1_p1, *pol1_p2)
            edge_2 = geometry.Line(*pol2_p1, *pol2_p2)
            if line_line(edge_1, edge_2):
                return True
            pol2_p1 = pol2_p2
        pol1_p1 = pol1_p2

    return False
