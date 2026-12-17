__all__ = ["shape",
           "point",
           "rect",
           "circle",
           "ellipse",
           "polygon",
           "surface"]


def gradient(pos_1, pos_2):
    pos = pos_2 - pos_1
    return pos.y / pos.x


def shape(shape_general, pos):
    return shape_general.collide_point(pos)


def point(pos_1, pos_2):
    return int(pos_1.x) == int(pos_2.x) and int(pos_1.y) == int(pos_2.y)


def rect(pos, shape_rect):
    return shape_rect.x <= pos.x < shape_rect.x2 and shape_rect.y <= pos.y < shape_rect.y2


def circle(pos, shape_circle):
    return shape_circle.pos_m.distance_squared_to(pos) <= shape_circle.radius**2


def ellipse(pos, shape_ellipse):
    if shape_ellipse.radius_x == 0 or shape_ellipse.radius_y == 0: return False

    ellipse_x = ((pos.x - shape_ellipse.xm) / shape_ellipse.radius_x) ** 2
    ellipse_y = ((pos.y - shape_ellipse.ym) / shape_ellipse.radius_y) ** 2
    return ellipse_x + ellipse_y <= 1


def polygon(pos, shape_polygon):
    if not rect(pos, shape_polygon):
        return False

    x_right = 0
    points = shape_polygon.points
    pol_point_1 = points[-1]

    for pol_point_2 in points:
        min_y = min(pol_point_1.y, pol_point_2.y)
        max_y = max(pol_point_1.y, pol_point_2.y)

        if min_y <= pos.y < max_y:
            if pol_point_1.x != pol_point_2.x:
                grad = gradient(pol_point_1, pol_point_2)
                x = (pos.y - pol_point_1.y) / grad + pol_point_1.x
            else:
                x = pol_point_1.x
            if x > pos.x:
                x_right += 1
        pol_point_1 = pol_point_2

    return x_right % 2 == 1


def surface(pos, shape_surface):
    if not rect(pos, shape_surface):
        return False

    x = int(pos.x - shape_surface.x)
    y = int(pos.y - shape_surface.y)

    if not shape_surface.surface.get_rect().collidepoint(x, y):
        return False

    return shape_surface.surface.get_at((x, y)).a != 0
