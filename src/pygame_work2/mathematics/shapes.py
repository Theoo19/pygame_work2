"""Shapes without a visual representation: points, boxes, rects, lines, circles, ellipses and polygons."""
from copy import deepcopy

import pygame
from pygame import Color

from . import collision, geometry
from ..logic.common import represent

__all__ = [
    "Point",
    "Rect",
    "Line",
    "Circle",
    "Ellipse",
    "Polygon",
]


class Point:
    """A class to represent a point with no visual representation in two-dimensional space."""

    def __init__(self, x, y):
        """Initiate Point object.

        :type x: float
        :type y: float
        """
        self.x = x
        self.y = y

    def move_x(self, dx):
        """Move x-coordinate a given dx amount.

        :type dx: float
        """
        self.set_x(self.x + dx)

    def move_y(self, dy):
        """Move y-coordinate a given dy amount.

        :type dy: float
        """
        self.set_y(self.y + dy)

    def move(self, dx, dy):
        """Move x- and y-coordinate given dx and dy amounts.

        :type dx: float
        :type dy: float
        """
        self.set_pos(self.x + dx, self.y + dy)

    def set_x(self, x):
        """Set x-coordinate to a given value.

        :type x: float
        """
        self.x = x

    def set_y(self, y):
        """Set y-coordinate to a given value.

        :type y: float
        """
        self.y = y

    def set_pos(self, x, y):
        """Set x- and y-coordinate to given values.

        :type x: float
        :type y: float
        """
        self.set_x(x)
        self.set_y(y)

    def draw(self, surface):
        """Draw shapes to a given surface.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This class will
        have a basic black ring as representation on a surface.

        :type surface: _Surface
        """
        pygame.draw.circle(surface, Color(0, 0, 0), (self.x, self.y), 5, 1)

    def loop_behavior(self):
        """Code behavior of the shapes during the loop of the application.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This function
        will be called once per application tick and will alter the behavior of a shapes during its presence in the
        application. This class should have no extra behavior during the application loop.
        """
        pass

    def distance_to(self, point):
        """Calculate distance between self and given point.

        :type point: Point
        :return: distance between self and given point
        :rtype: float
        """
        return geometry.distance(self, point)

    def angle_to(self, point):
        """Calculate angle between self and given point.

        :type point: Point
        :return: angle in radians between self and given point
        :rtype: float
        """
        return geometry.angle(self, point)

    def gradient(self, point):
        """Calculate gradient between self and given point.

        :type point: Point
        :return: gradient between self and given point
        :rtype: float
        """
        return geometry.gradient(self, point)

    def rotate_along_origin(self, angle):
        """Rotate point relative to origin (0, 0) given an angle.

        :param angle: angle in radians to rotate point with
        :type angle: float
        """
        x2, y2 = geometry.rotate_along_origin(self, angle)
        self.set_pos(x2, y2)

    def in_rect(self, rect):
        return collision.rect_point(rect, self)

    def in_circle(self, circle):
        return collision.circle_point(circle, self)

    def in_polygon(self, polygon):
        return collision.polygon_point(polygon, self)

    # TODO: what are these methods?
    def add(self, p2):
        """Add x- and y-coordinate values of given point to x- and y-coordinate values of self.

        :type p2: Point
        """
        self.set_pos(self.x + p2.x, self.y + p2.y)

    def sub(self, p2):
        """Subtract x- and y-coordinate values of given point from x- and y-coordinate values of self.

        :type p2: Point
        """
        self.set_pos(self.x - p2.x, self.y - p2.y)

    def mul(self, n):
        """Multiply x- and y-coordinate values with a constant.

        :type n: float
        """
        self.set_pos(self.x * n, self.y * n)

    def truediv(self, n):
        """True divide x- and y-coordinate values with a constant.

        :type n: float
        """
        self.set_pos(self.x / n, self.y / n)

    def floordiv(self, n):
        """Floor divide x- and y-coordinate values with a constant.

        :type n: float
        """
        self.set_pos(self.x // n, self.y // n)

    def mod(self, n):
        """Modulo x- and y-coordinate values with a constant

        :type n: float
        """
        self.set_pos(self.x % n, self.y % n)

    def __add__(self, p2):
        """Return self + p2."""
        p1 = deepcopy(self)
        p1.add(p2)
        return p1

    def __sub__(self, p2):
        """Return self - p2."""
        p1 = deepcopy(self)
        p1.sub(p2)
        return p1

    def __mul__(self, n):
        """Return self * n."""
        p1 = deepcopy(self)
        p1.mul(n)
        return p1

    def __truediv__(self, n):
        """Return self / n."""
        p1 = deepcopy(self)
        self.truediv(n)
        return p1

    def __floordiv__(self, n):
        """Return self // n."""
        p1 = deepcopy(self)
        p1.floordiv(n)
        return p1

    def __mod__(self, n):
        """return self % n."""
        p1 = deepcopy(self)
        p1.mod(n)
        return p1

    def __getitem__(self, item):
        """Get x- or y-coordinate depending on the index.

        :type item: int
        :rtype: float
        """
        if item == 0:
            return self.x
        if item == 1:
            return self.y
        raise IndexError

    def __iter__(self):
        """Initiate iteration sequence.

        :return: self
        :rtype: Point
        """
        self.__index = 0
        return self

    def __len__(self):
        """Return dimension of self. Is always 2 for two-dimensional Point.

        :return: dimension of self
        :rtype: int
        """
        return 2

    def __next__(self):
        """Progress iteration sequence.

        :rtype: float
        """
        if self.__index == 0:
            self.__index += 1
            return self.x
        if self.__index == 1:
            self.__index += 1
            return self.y
        raise StopIteration

    def __repr__(self):
        """Return repr(self)."""
        return represent("x y", self.x, self.y)


class Rect(Point):
    """A class to represent a rectangle with no visual representation in two-dimensional space."""

    def __init__(self, x, y, width, height):
        Point.__init__(self, x, y)
        self.width = width
        self.height = height
        self.x2 = self.x + self.width
        self.y2 = self.y + self.height

    def _update_x2(self):
        """Update right x-coordinate x2."""
        self.x2 = self.x + self.width

    def _update_y2(self):
        """Update bottom y-coordinate y2."""
        self.y2 = self.y + self.height

    def set_x(self, x):
        """Set x-coordinate to a given value.

        :type x: float
        """
        Point.set_x(self, x)
        self._update_x2()

    def set_y(self, y):
        """Set y-coordinate to a given value.

        :type y: float
        """
        Point.set_y(self, y)
        self._update_y2()

    def set_pos(self, x, y):
        """Set x- and y-coordinate to given values.

        :type x: float
        :type y: float
        """
        self.set_x(x)
        self.set_y(y)

    def move_width(self, d_width):
        """Move width a given amount d_width.

        :type d_width: float
        """
        self.set_width(self.width + d_width)

    def move_height(self, d_height):
        """Move height a given amount d_height.

        :type d_height: float
        """
        self.set_height(self.height + d_height)

    def move_size(self, d_width, d_height):
        """Move width and height given amounts d_width and d_height.

        :type d_width: float
        :type d_height: float
        """
        self.set_size(self.width + d_width, self.height + d_height)

    def set_width(self, width):
        """Set width to a given value.

        :type width: float
        """
        self.width = width
        self._update_x2()

    def set_height(self, height):
        """Set height to a given value.

        :type height: float
        """
        self.height = height
        self._update_y2()

    def set_size(self, width, height):
        """Set width and height to given values.

        :type width: float
        :type height: float
        """
        self.set_width(width)
        self.set_height(height)

    def draw(self, surface):
        """Draw shapes to a given surface.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This class will
        have a basic black box as representation on a surface.

        :type surface: _Surface
        """
        pygame.draw.rect(surface, Color(0, 0, 0), ((self.x, self.y), (self.width, self.height)), 1)

    def collide_point(self, point):
        """Check if point is within the boundaries of the Rect

        :type point: Point
        :rtype: bool
        """
        return collision.rect_point(self, point)

    def __getitem__(self, item):
        """Get x-, y-coordinate, width or height depending on the index.

        :type item: int
        :rtype: float
        """
        match item:
            case 0:
                return self.x
            case 1:
                return self.y
            case 2:
                return self.width
            case 3:
                return self.height
            case _:
                raise IndexError

    def __iter__(self):
        """Initiate iteration sequence.

        :return: self
        :rtype: Rect
        """
        self.__index = 0
        return self

    def __len__(self):
        """Return dimension of self. Is always 4 for two-dimensional Rect.

        :return: dimension of self
        :rtype: int
        """
        return 4

    def __next__(self):
        """Progress iteration sequence.

        :rtype: float
        """
        match self.__index:
            case 0:
                self.__index += 1
                return self.x
            case 1:
                self.__index += 1
                return self.y
            case 2:
                self.__index += 1
                return self.width
            case 3:
                self.__index += 1
                return self.height
            case _:
                raise StopIteration

    def __repr__(self):
        """Return repr(self)."""
        return represent("x y width height", self.x, self.y, self.width, self.height)


class Line(Rect):
    """A class to represent a line with color and thickness in two-dimensional space."""

    def __init__(self, x, y, width, height):
        """Initiate Line  object, inheriting from Box class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        """
        Rect.__init__(self, x, y, width, height)

    def get_length(self):
        """Get length of the line.

        :rtype: float
        """
        return geometry.distance(self, (self.x2, self.y2))

    def get_angle(self):
        """Get angle of the line in radians.

        :rtype: float
        """
        return geometry.angle(self, (self.x2, self.y2))

    def set_angle(self, angle):
        """Update width and height using angle argument in radians.

        :type angle: float
        """
        width, height = geometry.get_dimensions(angle, self.get_length())
        self.set_size(width, height)

    def set_length(self, length):
        """Update width and height using length argument.

        :type length: float
        """
        width, height = geometry.get_dimensions2((self.x, self.y), (self.x2, self.y2), length)
        self.set_size(width, height)

    def draw(self, surface):
        """Draw shapes to a given surface.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This class will
        have a basic black line as representation on a surface.

        :type surface: _Surface
        """
        pygame.draw.line(surface, Color(0, 0, 0), (self.x, self.y), (self.x2, self.y2), 1)

    def __repr__(self):
        """Return repr(self)."""
        return represent("x y x2 y2", self.x, self.y, self.x2, self.y2)

    @staticmethod
    def from_angle(x, y, length, angle):
        """Create Line from given length and angle.

        :type x: float
        :type y: float
        :type length: float
        :type angle: float
        :rtype: Line
        """
        width, height = geometry.get_dimensions(angle, length)
        return Line(x, y, width, height)

    @staticmethod
    def from_points(x, y, x2, y2):
        """Create Line from given secondary point.

        :type x: float
        :type y: float
        :type x2: float
        :type y2: float
        :rtype: Line
        """
        return Line(x, y, x2 - x, y2 - y)


class Circle(Rect):
    """A class to represent a line with color in two-dimensional space."""

    def __init__(self, x, y, radius):
        """Initiate Circle object, inheriting from Box class.

        :type x: float
        :type y: float
        :type radius: float
        """
        Rect.__init__(self, x, y, radius * 2, radius * 2)
        self.radius = radius
        self.xm = int(self.x + self.radius)
        self.ym = int(self.y + self.radius)

    def _update_xm(self):
        """Update middle x-coordinate."""
        self.xm = int(self.x + self.radius)

    def _update_ym(self):
        """Update middle y-coordinate."""
        self.ym = int(self.y + self.radius)

    def move_x(self, dx):
        """Move x-coordinate a given amount dx.

        :type dx: float
        """
        Rect.move_x(self, dx)
        self._update_xm()

    def move_y(self, dy):
        """Move y-coordinate a given amount dy.

        :type dy: float
        """
        Rect.move_y(self, dy)
        self._update_ym()

    def move(self, dx, dy):
        """Move x- and y-coordinate given amounts dx and dy.

        :type dx: float
        :type dy: float
        """
        self.move_x(dx)
        self.move_y(dy)

    def set_x(self, x):
        """Set x-coordinate to a given value.

        :type x: float
        """
        Rect.set_x(self, x)
        self._update_xm()

    def set_y(self, y):
        """Set y-coordinate to a given value.

        :type y: float
        """
        Rect.set_y(self, y)
        self._update_ym()

    def set_pos(self, x, y):
        """Set x- and y-coordinate to given values.

        :type x: float
        :type y: float
        """
        self.set_x(x)
        self.set_y(y)

    def set_middle_pos(self, x, y):
        """Set middle x- and y-coordinate to given values.

        :type x: float
        :type y: float
        """
        self.set_x(x - self.radius)
        self.set_y(y - self.radius)

    def move_width(self, d_width):
        """Move radius a given amount d_width.

        :type d_width: float
        """
        self.move_radius(d_width / 2)

    def move_height(self, d_height):
        """Move radius a given amount d_height.

        :type d_height: float
        """
        self.move_radius(d_height / 2)

    def move_size(self, d_width, d_height):
        """Move radius with smallest argument.

        :type d_width: float
        :type d_height: float
        """
        self.move_radius(min(d_width, d_height) / 2)

    def set_width(self, width):
        """Set radius to a given value.

        :type width: float
        """
        self.set_radius(width / 2)

    def set_height(self, height):
        """Set radius to a given value.

        :type height: float
        """
        self.set_radius(height / 2)

    def set_size(self, width, height):
        """Set radius to smallest argument.

        :type width: float
        :type height: float
        """
        self.set_radius(min(width, height) / 2)

    def move_radius(self, d_radius):
        """Move radius a given amount.

        :type d_radius: float
        """
        self.radius += d_radius
        Rect.move_width(self, d_radius * 2)
        Rect.move_height(self, d_radius * 2)

    def set_radius(self, radius):
        """Set radius to a given value.

        :type radius: float
        """
        self.radius = radius
        Rect.set_width(self, self.radius * 2)
        Rect.set_height(self, self.radius * 2)

    def get_middle_pos(self):
        """Get middle x- and y-coordinate.

        :rtype: Point
        """
        return Point(self.xm, self.ym)

    def draw(self, surface):
        """Draw shapes to a given surface.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This class will
        have a basic black circle as representation on a surface.

        :type surface: _Surface
        """
        pygame.draw.circle(surface, Color(0, 0, 0), (self.xm, self.ym), int(self.radius), 1)

    def collide_point(self, point):
        """Check if point is within the boundaries of the Circle

        :type point: Point
        :rtype: bool
        """
        return collision.circle_point(self, point)

    def __repr__(self):
        """Return repr(self)."""
        return represent("x y radius", self.x, self.y, self.radius)


class Ellipse(Rect):
    """A class to represent an ellipse with color in two-dimensional space."""

    def __init__(self, x, y, width, height):
        """Initiate Ellipse object, inheriting from Box class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        """
        Rect.__init__(self, x, y, width, height)

    def draw(self, surface):
        """Draw shapes to a given surface.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This class will
        have a basic black ellipse as representation on a surface.

        :type surface: _Surface
        """
        pygame.draw.ellipse(surface, Color(0, 0, 0), ((self.x, self.y), (self.width, self.height)), 1)


class Polygon(Rect):
    """A class to represent a collection of points with no visual representation in two-dimensional space."""

    def __init__(self, x, y, width, height, points):
        """Initiate Polygon object, inheriting from Box class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        :type points: Polygon or list of Point or tuple of Point or list of (float, float) or tuple of (float, float)
        """
        Rect.__init__(self, x, y, width, height)
        self.points = tuple(Point(p[0], p[1]) for p in points)
        self._update_pos()
        self._update_size()
        self.ratios = tuple((point.x / self.width, point.y / self.height) for point in self.points)

    def _update_size(self):
        """Find largest width- and height-difference between two points and set values as width and height."""
        for p1 in self.points:
            for p2 in self.points:
                if p1 != p2:
                    width = abs(p1.x - p2.x)
                    height = abs(p1.y - p2.y)
                    if width > self.width:
                        Rect.set_width(self, width)
                    if height > self.height:
                        Rect.set_height(self, height)

    def _update_pos(self):
        """Update points tuple to be compatible with x- and y-coordinate

        Calculate smallest distances dx and dy between x- and y-coordinates of self and of points from self.points.
        When smallest dx and dy are found, the positions of the points in self.points are updated accordingly.
        """

        dx = self.points[0].x - self.x
        dy = self.points[0].y - self.y
        for point in self.points[1:]:
            x_difference = point.x - self.x
            y_difference = point.y - self.y
            if x_difference < dx:
                dx = x_difference
            if y_difference < dy:
                dy = y_difference
        self._update_points_pos(-dx, -dy)

    def _update_points_width(self, new_width):
        """Set width to a given value and update the points to scale accordingly.

        :type new_width: float
        """
        for i in range(0, len(self.points)):
            ratio_width = self.ratios[i][0]
            self.points[i].set_x(self.x + ratio_width * new_width)

    def _update_points_height(self, new_height):
        """Set height to a given value and update the points to scale accordingly.

        :type new_height: float
        """
        for i in range(0, len(self.points)):
            ratio_height = self.ratios[i][1]
            self.points[i].set_y(self.y + ratio_height * new_height)

    def _update_points_x(self, dx):
        """Move all points a certain amount dx along the x-axis.

        :type dx: float
        """
        for point in self.points:
            point.move_x(dx)

    def _update_points_y(self, dy):
        """Move all points a certain amount dy along the y-axis.

        :type dy: float
        """
        for point in self.points:
            point.move_y(dy)

    def _update_points_pos(self, dx, dy):
        """Move all points certain amounts dx and dy.

        :type dx: float
        :type dy: float
        """
        for point in self.points:
            point.move(dx, dy)

    def set_x(self, x):
        """Set x-coordinate to a given value.

        :type x: float
        """
        self._update_points_x(x - self.x)
        Rect.set_x(self, x)

    def set_y(self, y):
        """Set y-coordinate to a given value.

        :type y: float
        """
        self._update_points_y(y - self.y)
        Rect.set_y(self, y)

    def set_width(self, width):
        """Set width to a given value.

        :type width: float
        """
        self._update_points_width(width)
        Rect.set_width(self, width)

    def set_height(self, height):
        """Set height to a given value.

        :type height: float
        """
        self._update_points_height(height)
        Rect.set_height(self, height)

    def set_points(self, points):
        """Set new points and update points tuple to be compatible with x- and y-coordinate.

        :type points: Polygon or list of Point or tuple of Point or list of (float, float) or tuple of (float, float)
        """
        self.points = tuple(Point(p[0], p[1]) for p in points)
        self._update_pos()
        self._update_size()
        self.ratios = tuple((point.x / self.width, point.y / self.height) for point in self.points)

    def draw(self, surface):
        """Draw shapes to a given surface.

        This function is meant as a template for all subclasses to inherit and fill in when necessary. This class will
        have a basic black polygon as representation on a surface.

        :type surface: _Surface
        """
        pygame.draw.polygon(surface, Color(0, 0, 0), self.points, 1)

    def get_points_avg(self):
        return geometry.get_points_avg(self)

    def rotate(self, angle):
        """Rotate all points around centre point a given amount of radians

        :type angle: float
        """
        xm, ym = self.get_points_avg()

        for point in self.points:
            angle_2 = geometry.angle((xm, ym), point) + angle
            length = geometry.distance((xm, ym), point)
            width, height = geometry.get_dimensions(angle_2, length)
            point.set_pos(xm + width, ym + height)
        self._update_size()

    def collide_point(self, point):
        """Check if point is within the boundaries of the Polygon

        :type point: Point
        :rtype: bool
        """
        return collision.polygon_point(self, point)

    def __getitem__(self, item):
        """Get certain point depending on the index.

        :type item: int
        :rtype: Point
        """
        return self.points[item]

    def __iter__(self):
        """Initiate iteration sequence.

        :return: self
        :rtype: Polygon
        """
        self.__index = 0
        return self

    def __len__(self):
        """Return length of points tuple.

        :rtype: int
        """
        return len(self.points)

    def __next__(self):
        """Progress iteration sequence.

        :rtype: Point
        """
        if self.__index < len(self.points):
            point = self.points[self.__index]
            self.__index += 1
            return point
        self._update_pos()
        self._update_size()
        self.ratios = tuple((point.x / self.width, point.y / self.height) for point in self.points)
        raise StopIteration

    def __repr__(self):
        """Return repr(self)."""
        return represent("x y width height points_amount", self.x, self.y, self.width, self.height, len(self))
