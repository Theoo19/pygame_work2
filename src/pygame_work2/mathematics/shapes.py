from pygame import Vector2
from abc import ABC, abstractmethod
from math import degrees, radians, inf

from . import collision, geometry

__all__ = [
    "Vector2",
    "Shape",
    "PointsShape",
    "Rect",
    "Line",
    "Circle",
    "Ellipse",
    "Polygon",
]


class Shape(ABC):
    # Updating methods each class should implement
    @abstractmethod
    def _bounds(self): ...

    @abstractmethod
    def _translate(self, dx, dy): ...

    @abstractmethod
    def _resize(self, width, height): ...

    @abstractmethod
    def collide_point(self, point): ...

    # Setters based on _translate and _resize
    def move(self, dx, dy): self._translate(dx, dy)
    def set_pos(self, x, y): self._translate(x - self.x, y - self.y)
    def set_pos_m(self, xm, ym): self._translate(xm - self.xm, ym - self.ym)
    def set_pos_2(self, x2, y2): self._translate(x2 - self.x2, y2 - self.y2)
    def set_size(self, width, height): self._resize(width, height)

   # Scalar position properties
    @property
    def x(self): return self._bounds()[0]
    @x.setter
    def x(self, value): self.set_pos(value, self.y)

    @property
    def y(self): return self._bounds()[1]
    @y.setter
    def y(self, value): self.set_pos(self.x, value)

    @property
    def xm(self): return self.x + self.width / 2
    @xm.setter
    def xm(self, value): self.move(value - self.xm, 0)

    @property
    def ym(self): return self.y + self.height / 2
    @ym.setter
    def ym(self, value): self.move(0, value - self.ym)

    @property
    def x2(self): return self.x + self.width
    @x2.setter
    def x2(self, value): self.move(value - self.x2, 0)

    @property
    def y2(self): return self.y + self.height
    @y2.setter
    def y2(self, value): self.move(0, value - self.y2)

    # Scalar size properties
    @property
    def width(self): return self._bounds()[2]
    @width.setter
    def width(self, value): self.set_size(value, self.height)

    @property
    def height(self): return self._bounds()[3]
    @height.setter
    def height(self, value): self.set_size(self.width, value)

    # Vector position properties
    @property
    def pos(self): return Vector2(self.x, self.y)
    @pos.setter
    def pos(self, value): self.set_pos(*value)

    @property
    def pos_m(self): return Vector2(self.xm, self.ym)
    @pos_m.setter
    def pos_m(self, value): self.set_pos_m(*value)

    @property
    def pos_2(self): return Vector2(self.x2, self.y2)
    @pos_2.setter
    def pos_2(self, value): self.set_pos_2(*value)

    # Vector size properties
    @property
    def size(self): return Vector2(self.width, self.height)
    @size.setter
    def size(self, value): self.set_size(*value)

    def __iter__(self): return iter(self._bounds())

    def __len__(self): return 4

    def __getitem__(self, index): return self._bounds()[index]

    def __contains__(self, point): return self.collide_point(point)

    def __str__(self):
        return f"<{type(self).__name__} pos={tuple(self.pos)} size={tuple(self.size)}>"


class PointsShape(Shape):
    def __init__(self, points):
        self._points = tuple()
        self.set_points(points)

    def _bounds(self):
        x_values = list(point.x for point in self._points)
        y_values = list(point.y for point in self._points)
        min_x, min_y = min(x_values), min(y_values)
        max_x, max_y = max(x_values), max(y_values)
        return min_x, min_y, max_x - min_x, max_y - min_y

    def _translate(self, dx, dy):
        for point in self._points:
            point += (dx, dy)

    def _resize(self, width, height):
        x, y, old_width, old_height = self._bounds()
        ratio_x = width / old_width if old_width else 1
        ratio_y = height / old_height if old_height else 1

        for point in self._points:
            dx = ratio_x * (point.x - x)
            dy = ratio_y * (point.y - y)
            point.update(x + dx, y + dy)

    def _set_points(self, points, min_points, max_points):
        points = tuple(Vector2(*x_y) for x_y in points)

        if not min_points <= len(points) <= max_points:
            if max_points == min_points:
                msg = f"{type(self).__name__} needs exactly {min_points} points"
            elif max_points == inf:
                msg = f"{type(self).__name__} needs at least {min_points} points"
            else:
                msg = f"{type(self).__name__} needs between {min_points} and {max_points} points"
            raise ValueError(msg)

        self._points = points

    def set_points(self, points):
        self._set_points(points, 1, inf)

    def collide_point(self, point):
        return collision.polygon_point(self.points, point)

    def rotate_rad(self, angle, center=None):
        center = Vector2(center) if center is not None else geometry.get_points_avg(self)
        for point in self._points:
            offset = (point - center).rotate_rad(-angle)
            point.update(center + offset)

    def rotate(self, angle, center=None):
        self.rotate_rad(radians(angle), center)

    @property
    def points(self): return tuple(point.copy() for point in self._points)
    @points.setter
    def points(self, value): self.set_points(value)


class Rect(Shape):
    def __init__(self, x, y, width, height):
        self._pos = Vector2(x, y)
        self._size = Vector2(width, height)

    def _bounds(self): return self._pos.x, self._pos.y, self._size.x, self._size.y

    def _translate(self, dx, dy): self._pos += (dx, dy)

    def _resize(self, width, height): self._size.update(width, height)

    def collide_point(self, point): return collision.rect_point(self, point)


class Ellipse(Shape):
    def __init__(self, xm, ym, radius_x, radius_y):
        self._pos_m = Vector2(xm, ym)
        self._radius = Vector2(radius_x, radius_y)

    def _bounds(self):
        return self._pos_m.x - self._radius.x, self._pos_m.y - self._radius.y, self._radius.x * 2, self._radius.y * 2

    def _translate(self, dx, dy): self._pos_m += (dx, dy)

    def _resize(self, width, height):
        x, y = self.x, self.y
        self._radius.update(width / 2, height / 2)
        self.set_pos(x, y)

    def collide_point(self, point): return collision.ellipse_point(self, point)

    @property
    def radius_x(self): return self._radius.x
    @radius_x.setter
    def radius_x(self, value): self.set_size(value * 2, self.radius_y * 2)

    @property
    def radius_y(self): return self._radius.y
    @radius_y.setter
    def radius_y(self, value): self.set_size(self.radius_x * 2, value * 2)


class Circle(Shape):
    def __init__(self, xm, ym, radius):
        self._pos_m = Vector2(xm, ym)
        self._radius = radius

    def _bounds(self):
        return self._pos_m.x - self.radius, self._pos_m.y - self.radius, 2 * self.radius, 2 * self.radius

    def _translate(self, dx, dy): self._pos_m += (dx, dy)

    def _resize(self, width, height):
        x, y = self.x, self.y
        self._radius = min(width, height) / 2
        self.set_pos(x, y)

    def collide_point(self, point): return collision.circle_point(self, point)

    @property
    def radius(self): return self._radius
    @radius.setter
    def radius(self, value): self.set_size(2 * value, 2 * value)

    @Shape.width.setter
    def width(self, value): self.radius = value

    @Shape.height.setter
    def height(self, value): self.radius = value


class Line(PointsShape):
    def __init__(self, x1, y1, x2, y2):
        super().__init__([(x1, y1), (x2, y2)])

    def _resize(self, width, height):
        point_1, point_2 = self._points

        sign_x = 1 if point_2.x >= point_1.x else -1
        sign_y = 1 if point_2.y >= point_1.y else -1
        dx = sign_x * width
        dy = sign_y * height

        x, y = self.x, self.y
        point_2.update(point_1.x + dx, point_1.y + dy)
        self.set_pos(x, y)

    @property
    def pos_end_1(self): return self._points[0].copy()
    @pos_end_1.setter
    def pos_end_1(self, value): self._points[0].update(*value)

    @property
    def pos_end_2(self): return self._points[1].copy()
    @pos_end_2.setter
    def pos_end_2(self, value): self._points[1].update(*value)

    @property
    def length(self): return self._points[0].distance_to(self._points[1])
    @length.setter
    def length(self, value):
        point_1, point_2 = self._points

        offset = point_2 - point_1
        if offset.length() == 0: offset = Vector2(1, 0)
        offset.scale_to_length(value)
        point_2.update(point_1 + offset)

    @property
    def angle_rad(self): return (self._points[1] - self._points[0]).angle_rad()
    @angle_rad.setter
    def angle_rad(self, value):
        point_1, point_2 = self._points

        offset = Vector2(self.length, 0).rotate_rad(-value)
        point_2.update(point_1 + offset)

    @property
    def angle(self): return degrees(self.angle_rad)
    @angle.setter
    def angle(self, value): self.angle_rad = radians(value)

    def set_points(self, points):
        self._set_points(points, 2, 2)

    @classmethod
    def from_angle_rad(cls, x, y, length, angle_rad):
        line = cls(x, y, 0, 0)
        line.length = length
        line.angle_rad = angle_rad
        return line

    @classmethod
    def from_angle(cls, x, y, length, angle):
        return cls.from_angle_rad(x, y, length, radians(angle))

    @classmethod
    def from_size(cls, x, y, width, height):
        return cls(x, y, x + width, y + height)


class Polygon(PointsShape):
    def __init__(self, points):
        self._rect = (0, 0, 0, 0)
        super().__init__(points)

    def _update_bounds(self):
        self._rect = super()._bounds()

    def _bounds(self): return self._rect

    def _translate(self, dx, dy):
        super()._translate(dx, dy)
        self._update_bounds()

    def _resize(self, width, height):
        super()._resize(width, height)
        self._update_bounds()

    def rotate_rad(self, angle, center=None):
        super().rotate_rad(angle, center)
        self._update_bounds()

    def set_points(self, points):
        self._set_points(points, 3, inf)
        self._update_bounds()
