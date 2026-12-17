__all__ = ["line"]


def line(shape_line_1, shape_line_2):
    def calc_b(shape_line, r):
        return shape_line.y1 - r * shape_line.x1

    def horizontal(shape_line, x1, dx):
        dy = shape_line.y2 - shape_line.y1
        r = dy / dx
        b = calc_b(shape_line, r)
        y = r * x1 + b
        return y_top < y < y_bottom

    dx_1 = shape_line_1.x2 - shape_line_1.x1
    dx_2 = shape_line_2.x2 - shape_line_2.x1

    if dx_1 == 0 and dx_2 == 0:
        return False

    if dx_1 == 0 or dx_2 == 0:
        y_top = max(min(shape_line_1.y1, shape_line_1.y2), min(shape_line_2.y1, shape_line_2.y2))
        y_bottom = min(max(shape_line_1.y1, shape_line_1.y2), max(shape_line_2.y1, shape_line_2.y2))
        if dx_1 == 0:
            return horizontal(shape_line_2, shape_line_1.x1, dx_2)
        if dx_2 == 0:
            return horizontal(shape_line_1, shape_line_2.x1, dx_1)

    dy_1 = shape_line_1.y2 - shape_line_1.y1
    dy_2 = shape_line_2.y2 - shape_line_2.y1
    r1 = dy_1 / dx_1
    r2 = dy_2 / dx_2
    dr = r1 - r2

    if dr == 0:
        return False

    b1 = calc_b(shape_line_1, r1)
    b2 = calc_b(shape_line_2, r2)
    x = round((b2 - b1) / dr)
    x_left = max(min(shape_line_1.x1, shape_line_1.x2), min(shape_line_2.x1, shape_line_2.x2))
    x_right = min(max(shape_line_1.x1, shape_line_1.x2), max(shape_line_2.x1, shape_line_2.x2))

    return x_left < x < x_right
