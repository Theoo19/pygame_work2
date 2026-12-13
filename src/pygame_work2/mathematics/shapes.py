from pygame import Vector2
from math import degrees, radians

from ..logic.common import represent
from . import collision, geometry

__all__ = [
    "Point",
    "Rect",
    "Line",
    "Circle",
    "Ellipse",
    "Polygon",
]


class Point(Vector2):
    # TODO add collision method with operator overloading
    def collide_shape(self, shape):
        return False
        # return collision.rect_point(rect, self)
        # return collision.circle_point(circle, self)
        # return collision.polygon_point(polygon, self)

    def angle_rad_to(self, point): return geometry.angle(self, point)

    def gradient(self, point): return geometry.gradient(self, point)


class Size(Vector2):
    def __init__(self, width, height):
        super().__init__(width, height)

    @property
    def width(self): return self.x
    @width.setter
    def width(self, value): self.x = value

    @property
    def height(self): return self.y
    @height.setter
    def height(self, value): self.y = value


class Rect:
    def __init__(self, x, y, width, height):
        self._pos = Point(x, y)
        self._size = Size(width, height)

    def set_pos(self, x, y): self._pos.update(x, y)

    def set_pos_m(self, xm, ym):
        self.xm = xm
        self.ym = ym
        
    def set_pos_2(self, x2, y2):
        self.x2 = x2
        self.y2 = y2

    def set_size(self, width, height): self._size.update(width, height)

    # Rect properties
    @property
    def pos(self): return self._pos.copy()
    @pos.setter
    def pos(self, value): self.set_pos(*value)

    @property
    def pos_m(self): return Point(self.xm, self.ym)
    @pos_m.setter
    def pos_m(self, value): self.set_pos_m(*value)
    
    @property
    def pos_2(self): return Point(self.x2, self.y2)
    @pos_2.setter
    def pos_2(self, value): self.set_pos_2(*value)

    @property
    def size(self): return self._size.copy()
    @size.setter
    def size(self, value): self.set_size(*value)

    # Scalar position properties
    @property
    def x(self): return self._pos.x
    @x.setter
    def x(self, value): self.set_pos(value, self.y)

    @property
    def y(self): return self._pos.y
    @y.setter
    def y(self, value): self.set_pos(self.x, value)

    @property
    def xm(self): return self.x + self.width / 2
    @xm.setter
    def xm(self, value): self.x = value - self.width / 2

    @property
    def ym(self): return self.y + self.height / 2
    @ym.setter
    def ym(self, value): self.y = value - self.height / 2

    @property
    def x2(self): return self.x + self.width
    @x2.setter
    def x2(self, value): self.x = value - self.width

    @property
    def y2(self): return self.y + self.height
    @y2.setter
    def y2(self, value): self.y = value - self.height

    # Scalars size properties
    @property
    def width(self): return self._size.width
    @width.setter
    def width(self, value): self.set_size(value, self.height)

    @property
    def height(self): return self._size.height
    @height.setter
    def height(self, value): self.set_size(self.width, value)
    
    def collide_point(self, point): return collision.rect_point(self, point)

    def __iter__(self):
        yield self.x
        yield self.y
        yield self.width
        yield self.height

    def __len__(self):
        return 4

    def __getitem__(self, index):
        return tuple(self)[index]

    def __str__(self):
        return represent("pos size", self.pos, self.size)


class Line:
    def __init__(self, end_x1, end_y1, end_x2, end_y2):
        self._pos_end_1 = Point(end_x1, end_y1)
        self._pos_end_2 = Point(end_x2, end_y2)

    def _translate(self, dx, dy):
        self.set_pos_end_1(self._pos_end_1.x + dx, self._pos_end_1.y + dy)
        self.set_pos_end_2(self._pos_end_2.x + dx, self._pos_end_2.y + dy)

    def set_pos(self, x, y):
        self.x = x
        self.y = y
        
    def set_pos_m(self, xm, ym):
        self.xm = xm
        self.ym = ym
        
    def set_pos_2(self, x2, y2):
        self.x2 = x2
        self.y2 = y2

    def set_size(self, width, height):
        self.width = width
        self.height = height

    def set_pos_end_1(self, x, y): self._pos_end_1.update(x, y)

    def set_pos_end_2(self, x, y): self._pos_end_2.update(x, y)

    # Line properties
    @property
    def pos_end_1(self): return self._pos_end_1.copy()
    @pos_end_1.setter
    def pos_end_1(self, value): self.set_pos_end_1(*value)

    @property
    def pos_end_2(self): return self._pos_end_2.copy()
    @pos_end_2.setter
    def pos_end_2(self, value): self.set_pos_end_2(*value)

    # Rect properties
    @property
    def pos(self): return Point(self.x, self.y)
    @pos.setter
    def pos(self, value): self.set_pos(*value)

    @property
    def pos_m(self): return Point(self.xm, self.ym)
    @pos_m.setter
    def pos_m(self, value): self.set_pos_m(*value)

    @property
    def pos_2(self): return Point(self.x2, self.y2)
    @pos_2.setter
    def pos_2(self, value): self.set_pos_2(*value)

    @property
    def size(self): return Size(self.width, self.height)
    @size.setter
    def size(self, value): self.set_size(*value)

    # Scalar position properties
    @property
    def x(self): return min(self._pos_end_1.x, self._pos_end_2.x)
    @x.setter
    def x(self, value): self._translate(value - self.x, 0)

    @property
    def y(self): return min(self._pos_end_1.y, self._pos_end_2.y)
    @y.setter
    def y(self, value): self._translate(0, value - self.y)

    @property
    def xm(self): return (self.x + self.x2) / 2
    @xm.setter
    def xm(self, value): self._translate(value - self.xm, 0)

    @property
    def ym(self): return (self.y + self.y2) / 2
    @ym.setter
    def ym(self, value): self._translate(0, value - self.ym)

    @property
    def x2(self): return max(self._pos_end_1.x, self._pos_end_2.x)
    @x2.setter
    def x2(self, value): self._translate(value - self.x2, 0)

    @property
    def y2(self): return max(self._pos_end_1.y, self._pos_end_2.y)
    @y2.setter
    def y2(self, value): self._translate(0, value - self.y2)

    # Scalar size properties
    @property
    def width(self): return self.x2 - self.x
    @width.setter
    def width(self, value):
        if self._pos_end_2.x >= self._pos_end_1.x:
            self.set_pos_end_2(self.x + value, self._pos_end_2.y)
        else:
            self.set_pos_end_1(self.x + value, self._pos_end_1.y)

    @property
    def height(self): return self.y2 - self.y
    @height.setter
    def height(self, value):
        if self._pos_end_2.y >= self._pos_end_1.y:
            self.set_pos_end_2(self._pos_end_2.x, self.y + value)
        else:
            self.set_pos_end_1(self._pos_end_1.x, self.y + value)

    @property
    def length(self):
        return self._pos_end_1.distance_to(self._pos_end_2)
    @length.setter
    def length(self, value):
        offset = self._pos_end_2 - self._pos_end_1
        if offset.length() == 0: offset = Vector2(1, 0)
        offset.scale_to_length(value)
        self.pos_end_2 = self._pos_end_1 + offset

    # Scalar orientation properties
    @property
    def angle_rad(self): return self._pos_end_1.angle_rad_to(self._pos_end_2)
    @angle_rad.setter
    def angle_rad(self, value):
        offset = Vector2(self.length, 0).rotate_rad(-value)
        self.pos_end_2 = self._pos_end_1 + offset

    @property
    def angle(self): return degrees(self.angle_rad)
    @angle.setter
    def angle(self, value): self.angle_rad = radians(value)

    def __iter__(self):
        yield self.x
        yield self.y
        yield self.width
        yield self.height

    def __len__(self):
        return 4

    def __getitem__(self, index):
        return tuple(self)[index]

    def __str__(self):
        return represent("pos_end_1 pos_end_2", self.pos_end_1, self.pos_end_2)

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
        line = cls(x, y, 0, 0)
        line.set_size(width, height)
        return line


class Circle:
    def __init__(self, xm, ym, radius):
        self._pos_m = Point(xm, ym)
        self._radius = radius

    def set_pos(self, x, y):
        self.x = x
        self.y = y
        
    def set_pos_m(self, xm, ym): self._pos_m.update(xm, ym)
    
    def set_pos_2(self, x2, y2):
        self.x2 = x2
        self.y2 = y2

    def set_size(self, width, height): self.set_radius(min(width, height) / 2)

    def set_radius(self, radius): self._radius = radius

    # Circle properties
    @property
    def radius(self): return self._radius
    @radius.setter
    def radius(self, value): self.set_radius(value)

    # Rect properties
    @property
    def pos(self): return Point(self.x, self.y)
    @pos.setter
    def pos(self, value): self.set_pos(*value)

    @property
    def pos_m(self): return self._pos_m.copy()
    @pos_m.setter
    def pos_m(self, value): self.set_pos_m(*value)

    @property
    def pos_2(self): return Point(self.x2, self.y2)
    @pos_2.setter
    def pos_2(self, value): self.set_pos_2(*value)

    @property
    def size(self): return Size(self.width, self.height)
    @size.setter
    def size(self, value): self.set_size(*value)

    # Scalar position properties
    @property
    def x(self): return self.xm - self.radius
    @x.setter
    def x(self, value): self.xm = value + self.radius

    @property
    def y(self): return self.ym - self.radius
    @y.setter
    def y(self, value): self.ym = value + self.radius

    @property
    def xm(self): return self._pos_m.x
    @xm.setter
    def xm(self, value): self.set_pos_m(value, self.ym)
    
    @property
    def ym(self): return self._pos_m.y
    @ym.setter
    def ym(self, value): self.set_pos_m(self.xm, value)
    
    @property
    def x2(self): return self.xm + self.radius
    @x2.setter
    def x2(self, value): self.xm = value - self.radius
    
    @property
    def y2(self): return self.ym + self.radius
    @y2.setter
    def y2(self, value): self.ym = value - self.radius

    # Scalar size properties
    @property
    def width(self): return self.radius * 2
    @width.setter
    def width(self, value): self.set_radius(value / 2)

    @property
    def height(self): return self.radius * 2
    @height.setter
    def height(self, value): self.set_radius(value / 2)

    def collide_point(self, point): return collision.circle_point(self, point)
    
    def __iter__(self):
        yield self.xm
        yield self.ym
        yield self.radius
        
    def __len__(self):
        return 3
    
    def __getitem__(self, index):
        return tuple(self)[index]
    
    def __str__(self):
        return represent("pos_m radius", self.pos_m, self.radius)


class Ellipse(Rect):
    def collide_point(self, point): pass

    # Ellipse properties
    @property
    def radius_x(self): return self.width / 2
    @radius_x.setter
    def radius_x(self, value): self.width = 2 * value

    @property
    def radius_y(self): return self.height / 2
    @radius_y.setter
    def radius_y(self, value): self.height = 2 * value


class Polygon(Rect):
    def __init__(self, points):
        super().__init__(0, 0, 0, 0)
        self._points = tuple()
        self.set_points(points)

    def _translate(self, dx, dy):
        for point in self._points:
            point.update(point.x + dx, point.y + dy)

    def _update_pos(self):
        x = min(point.x for point in self._points)
        y = min(point.y for point in self._points)
        self._pos.update(x, y)

    def _update_size(self):
        width = max(point.x for point in self._points) - self.x
        height = max(point.y for point in self._points) - self.y
        self._size.update(width, height)

    def _update(self):
        self._update_pos()
        self._update_size()

    def set_pos(self, x, y):
        self._translate(x - self.x, y - self.y)
        self._update_pos()

    def set_size(self, width, height):
        ratio_x = width / self.width if self.width else 1
        ratio_y = height / self.height if self.height else 1
        for point in self._points:
            dx = ratio_x * (point.x - self.x)
            dy = ratio_y * (point.y - self.y)
            point.update(self.x + dx, self.y + dy)
        self._update()

    def set_points(self, points):
        points = tuple(Point(*x_y) for x_y in points)
        if len(points) < 3:
            raise ValueError("A polygon needs at least 3 points")
        self._points = points
        self._update()

    # Polygon properties
    @property
    def points(self): return tuple(Point(*x_y) for x_y in self._points)
    @points.setter
    def points(self, value): self.set_points(value)

    def collide_point(self, point): pass

    def rotate_rad(self, angle, center=None):
        center = Vector2(center) if center is not None else geometry.get_points_avg(self)
        for point in self._points:
            offset = (point - center).rotate_rad(-angle)
            point.update(center + offset)
        self._update()

    def rotate(self, angle, center=None):
        self.rotate_rad(radians(angle), center)

    def __iter__(self): return (point.copy() for point in self._points)

    def __len__(self): return len(self._points)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return tuple(point.copy() for point in self._points[index])
        return self._points[index].copy()

    def __str__(self):
        return "<{}>".format(", ".join(str(point) for point in self.points))
