from pygame import Vector2, FRect
from abc import ABC, abstractmethod
from math import degrees, radians, inf

from .collide import point
from .measure import perimeter, area

__all__ = [
    "get_mean_point",
    "Shape",
    "PointsShape",
    "Rect",
    "Line",
    "Circle",
    "Ellipse",
    "Polygon",
]


def get_mean_point(points):
    xm = sum(pos.x for pos in points)
    ym = sum(pos.y for pos in points)
    return Vector2(xm, ym) / len(points)


class Shape(ABC):
    # Updating methods each class should implement
    @abstractmethod
    def _bounds(self): ...

    @abstractmethod
    def _translate(self, dx, dy): ...

    @abstractmethod
    def _resize(self, width, height): ...

    @abstractmethod
    def collide_point(self, pos): ...

    @abstractmethod
    def get_perimeter(self): ...

    @abstractmethod
    def get_area(self): ...

    # Updating methods each class can implement
    def _on_move(self, dx, dy): ...
    def _on_reshape(self): ...

    # Public entry points
    def move(self, dx, dy):
        self._translate(dx, dy)
        self._on_move(dx, dy)

    def set_size(self, width, height):
        if width < 0 or height < 0:
            raise ValueError("Size can't be negative")
        self._resize(width, height)
        self._on_reshape()

    # Setters based on _translate and _resize
    def set_pos(self, x, y): self.move(x - self.x, y - self.y)
    def set_pos_m(self, xm, ym): self.move(xm - self.xm, ym - self.ym)
    def set_pos_2(self, x2, y2): self.move(x2 - self.x2, y2 - self.y2)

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

    # Vector position and size properties
    @property
    def rect(self): return FRect(self._bounds())

    # Length and area properties
    @property
    def perimeter(self): return self.get_perimeter()

    @property
    def area(self): return self.get_area()

    def __iter__(self): return iter(self._bounds())

    def __len__(self): return 4

    def __getitem__(self, index): return self._bounds()[index]

    def __contains__(self, pos): return self.collide_point(pos)

    def __repr__(self):
        return f"<{type(self).__name__} pos={tuple(self.pos)} size={tuple(self.size)}>"


class PointsShape(Shape):
    _min_points = 1
    _max_points = inf

    def __init__(self, points):
        self._points = tuple()
        self.set_points(points)

    def _bounds(self):
        x_values = list(pos.x for pos in self._points)
        y_values = list(pos.y for pos in self._points)
        min_x, min_y = min(x_values), min(y_values)
        max_x, max_y = max(x_values), max(y_values)
        return min_x, min_y, max_x - min_x, max_y - min_y

    def _translate(self, dx, dy):
        for pos in self._points:
            pos += (dx, dy)

    def _resize(self, width, height):
        x, y, old_width, old_height = self._bounds()
        ratio_x = width / old_width if old_width else 1
        ratio_y = height / old_height if old_height else 1

        for pos in self._points:
            dx = ratio_x * (pos.x - x)
            dy = ratio_y * (pos.y - y)
            pos.update(x + dx, y + dy)

    def set_points(self, points):
        points = tuple(Vector2(*x_y) for x_y in points)

        if not self._min_points <= len(points) <= self._max_points:
            if self._max_points == self._min_points:
                msg = f"{type(self).__name__} needs exactly {self._min_points} points"
            elif self._max_points == inf:
                msg = f"{type(self).__name__} needs at least {self._min_points} points"
            else:
                msg = f"{type(self).__name__} needs between {self._min_points} and {self._max_points} points"
            raise ValueError(msg)

        self._points = points
        self._on_reshape()

    def rotate_rad(self, angle, center=None):
        center = Vector2(center) if center is not None else get_mean_point(self.points)
        for pos in self._points:
            offset = (pos - center).rotate_rad(-angle)
            pos.update(center + offset)
        self._on_reshape()

    def rotate(self, angle, center=None):
        self.rotate_rad(radians(angle), center)

    def collide_point(self, pos): return point.polygon(pos, self)

    def get_perimeter(self): return perimeter.polygon(self)

    def get_area(self): return area.polygon(self)


    @property
    def points(self): return tuple(pos.copy() for pos in self._points)
    @points.setter
    def points(self, value): self.set_points(value)


class Rect(Shape):
    def __init__(self, x, y, width, height):
        self._pos = Vector2(x, y)
        self._size = Vector2(width, height)

    def _bounds(self): return self._pos.x, self._pos.y, self._size.x, self._size.y

    def _translate(self, dx, dy): self._pos += (dx, dy)

    def _resize(self, width, height): self._size.update(width, height)

    def collide_point(self, pos): return point.rect(pos, self)

    def get_perimeter(self): return perimeter.rect(self)

    def get_area(self): return area.rect(self)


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
        self._translate(x - self.x, y - self.y)

    def collide_point(self, pos): return point.ellipse(pos, self)

    def get_perimeter(self): return perimeter.ellipse(self)

    def get_area(self): return area.ellipse(self)

    @property
    def radius(self): return self._radius.copy()
    @radius.setter
    def radius(self, value): self.set_size(value[0] * 2, value[1] * 2)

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
        self._translate(x - self.x, y - self.y)

    def collide_point(self, pos): return point.circle(pos, self)

    def get_perimeter(self): return perimeter.circle(self)

    def get_area(self): return area.circle(self)

    @property
    def radius(self): return self._radius
    @radius.setter
    def radius(self, value): self.set_size(2 * value, 2 * value)

    @Shape.width.setter
    def width(self, value): self.set_size(value, value)

    @Shape.height.setter
    def height(self, value): self.set_size(value, value)


class Line(PointsShape):
    _min_points = 2
    _max_points = 2

    def __init__(self, x1, y1, x2, y2):
        super().__init__([(x1, y1), (x2, y2)])

    def _resize(self, width, height):
        pos_1, pos_2 = self._points

        sign_x = 1 if pos_2.x >= pos_1.x else -1
        sign_y = 1 if pos_2.y >= pos_1.y else -1
        dx = sign_x * width
        dy = sign_y * height

        x, y = self.x, self.y
        pos_2.update(pos_1.x + dx, pos_1.y + dy)
        self._translate(x - self.x, y - self.y)

    def set_pos_end_1(self, x, y):
        self._points[0].update(x, y)
        self._on_reshape()

    def set_pos_end_2(self, x, y):
        self._points[1].update(x, y)
        self._on_reshape()

    def set_length(self, length):
        offset = self.pos_end_2 - self.pos_end_1
        if offset.length() == 0: offset = Vector2(1, 0)
        offset.scale_to_length(length)
        self.set_pos_end_2(*(self.pos_end_1 + offset))

    def set_angle_rad(self, angle):
        offset = Vector2(self.length, 0).rotate_rad(-angle)
        self.set_pos_end_2(*(self.pos_end_1 + offset))

    def set_angle(self, angle):
        self.set_angle_rad(radians(angle))

    @property
    def pos_end_1(self): return self._points[0].copy()
    @pos_end_1.setter
    def pos_end_1(self, value): self.set_pos_end_1(*value)

    @property
    def pos_end_2(self): return self._points[1].copy()
    @pos_end_2.setter
    def pos_end_2(self, value): self.set_pos_end_2(*value)

    @property
    def length(self): return self._points[0].distance_to(self._points[1])
    @length.setter
    def length(self, value): self.set_length(value)

    @property
    def angle_rad(self): return -(self._points[1] - self._points[0]).angle_rad
    @angle_rad.setter
    def angle_rad(self, value): self.set_angle_rad(value)

    @property
    def angle(self): return degrees(self.angle_rad)
    @angle.setter
    def angle(self, value): self.set_angle(value)

    @staticmethod
    def from_angle_rad(x, y, length, angle_rad):
        line = Line(x, y, 0, 0)
        line.length = length
        line.angle_rad = angle_rad
        return line

    @staticmethod
    def from_angle(x, y, length, angle):
        return Line.from_angle_rad(x, y, length, radians(angle))

    @staticmethod
    def from_size(x, y, width, height):
        return Line(x, y, x + width, y + height)


class Polygon(PointsShape):
    _min_points = 3

    def _bounds(self): return self._rect

    def _on_move(self, dx, dy):
        x, y, width, height = self._rect
        self._rect = (x + dx, y + dy, width, height)
        super()._on_move(dx, dy)

    def _on_reshape(self):
        self._rect = PointsShape._bounds(self)
        super()._on_reshape()
