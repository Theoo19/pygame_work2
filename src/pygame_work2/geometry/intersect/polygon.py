from .line import line as line_line

__all__ = ["polygon"]


class Line:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2


def polygon(shape_polygon_1, shape_polygon_2):
    points_1 = shape_polygon_1.points
    points_2 = shape_polygon_2.points

    pol1_p1 = points_1[-1]
    for pol1_p2 in points_1:
        pol2_p1 = points_2[-1]
        for pol2_p2 in points_2:
            edge_1 = Line(*pol1_p1, *pol1_p2)
            edge_2 = Line(*pol2_p1, *pol2_p2)
            if line_line(edge_1, edge_2):
                return True
            pol2_p1 = pol2_p2
        pol1_p1 = pol1_p2

    return False
