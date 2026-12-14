from pygame import draw, transform, Surface, Color, SRCALPHA, image, Vector2

from ..logic.constants import Default, TextStyle
from ..logic.common import represent, load_font
from ..mathematics import collide, geometry
from ..mathematics.geometry import Rect, Line, Circle, Ellipse, Polygon

__all__ = [
    "Entity",
    "SurfaceRect",
    "FilledRect",
    "FilledLine",
    "FilledCircle",
    "FilledEllipse",
    "FilledPolygon",
    "LineRect",
    "LineCircle",
    "LineEllipse",
    "LinePolygon",
    "Text",
]


class Entity:
    """Framework hooks for anything a Scene or Group can hold.

    Put Entity last in the bases (e.g. class FilledRect(Rect, Entity)), so real draw and tick methods from other
    parents take precedence over these defaults. It has no __init__ and no instance layout, so it combines safely
    with Surface and Vector2.
    """
    __slots__ = ()

    def tick(self, application):
        """Code behavior during one tick of the application loop.

        :return: True if something changed that needs redrawing, else False
        :rtype: bool
        """
        return False

    def draw(self, surface):
        """Draw self to a given surface.

        :type surface: _Surface
        """
        pass


class SurfaceRect(Surface, Rect):
    """A class to represent a rectangle with a two-dimensional color-array in two-dimensional space."""

    def __init__(self, x, y, width, height):
        """Initiate SurfaceRect object, inheriting from Surface and Box class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        """
        Rect.__init__(self, x, y, width, height)
        Surface.__init__(self, (self.width, self.height), SRCALPHA)

    def _update_surface_type(self):
        """Re-initiate Surface to update width and height"""
        Surface.__init__(self, (self.width, self.height), SRCALPHA)

    # TODO fix this all with the new Rect hooks
    def _update_surface(self):
        """Copy self, re-initiate Surface to update width and height, then blit copied self on new self"""
        surface = self.copy()
        self._update_surface_type()
        self.blit(surface, (0, 0))

    def set_surface(self, surface):
        """Set own surface to a given surface object and resize accordingly.

        :param surface: given surface object that gets drawn on self
        :type surface: _Surface
        """
        self.set_size(surface.get_width(), surface.get_height())
        self.fill(Color(0, 0, 0, 0))
        self.blit(surface, (0, 0))

    def chop(self, x, y, width, height):
        """Reset self to part of its own surface"""
        pass

    def flip(self, x_bool, y_bool):
        """Reset self to flipped version of surface, horizontally and/or vertically.

        :param x_bool: flip horizontal
        :type x_bool: bool
        :param y_bool: flip vertical
        :type y_bool: bool
        """
        self.set_surface(transform.flip(self, x_bool, y_bool))

    def rotate(self):
        """Reset self to rotation of its own surface."""
        pass

    def rotozoom(self):
        """Reset self to rotation and zoom of its own surface."""
        pass

    def scale(self, width, height):
        """Reset self to a scaled version of its own surface.

        :type width: float
        :type height: float
        """
        self.set_surface(transform.scale(self, (int(width), int(height))))

    def scale2x(self):
        """Reset self to a scaled version (2x) of its own surface."""
        pass

    def smoothscale(self):
        """Reset self to a smooth scaled version of its own surface."""
        pass

    def save(self, filename):
        """Save own surface to file.

        :type filename: str
        """
        image.save(self, filename)

    def tobytes(self, str_format, flipped=False):
        """Get string version of own surface.

        :param str_format: P, RGB, RGBX, RGBA, ARGB, RGBA_PREMULT, ARGB_PREMULT
        :type str_format: Literal
        :type flipped: bool
        :return: string of surface
        :rtype: bytes
        """
        return image.tobytes(self, str_format, flipped)

    def draw(self, surface):
        """Draw SurfaceRect to a given surface.

        :type surface: _Surface
        """
        surface.blit(self, (self.x, self.y))

    def collide_point(self, point):
        """Check if point is within the boundaries of the Box.

        :type point: Point
        :rtype: bool
        """
        return collide.point_surface(self, point)

    @staticmethod
    def from_surface(x, y, surface):
        """Create SurfaceRect from existing surface.

        :type x: float
        :type y: float
        :param surface: existing surface to load from
        :type surface: _Surface
        :rtype: SurfaceRect
        """
        new_surface = SurfaceRect(x, y, surface.get_width(), surface.get_height())
        new_surface.blit(surface, (0, 0))
        return new_surface

    @staticmethod
    def from_image(x, y, image_path):
        """Create SurfaceRect from existing image.

        :type x: float
        :type y: float
        :param image_path: path on OS to image
        :type image_path: str
        :rtype: SurfaceRect
        """
        return SurfaceRect.from_surface(x, y, image.load(image_path))


class FilledRect(Rect):
    """A class to represent a rectangle with color in two-dimensional space."""

    def __init__(self, x, y, width, height, color):
        """Initiate Box object, inheriting from Box class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        :param color: RGB color
        :type color: _Color or (int, int, int)
        """
        super().__init__(x, y, width, height)
        self.color = color

    def draw(self, surface):
        """Draw Rectangle to a given surface

        :type surface: _Surface
        """
        draw.rect(surface, self.color, self.rect)


class FilledLine(Line):
    def __init__(self, x1, y1, x2, y2, color, linewidth):

        super().__init__(x1, y1, x2, y2)
        self.color = color
        self.linewidth = linewidth

    def draw(self, surface):
        """Draw Line to a given surface

        :type surface: _Surface
        """
        draw.line(surface, self.color, self.pos_end_1, self.pos_end_2, self.linewidth)

    @classmethod
    def from_angle(cls, x, y, length, angle, color, linewidth):
        x2, y2 = Vector2.from_polar((length, angle))
        return cls(x, y, x2, y2, color, linewidth)

    @classmethod
    def from_size(cls, x, y, width, height, color, linewidth):
        return cls(x, y, x + width, y + height, color, linewidth)


class FilledCircle(Circle):
    def __init__(self, xm, ym, radius, color):
        super().__init__(xm, ym, radius)
        self.color = color

    def draw(self, surface):
        """Draw Circle to a given surface

        :type surface: _Surface
        """
        draw.circle(surface, self.color, self.pos_m, self.radius)


class FilledEllipse(Ellipse):
    def __init__(self, xm, ym, radius_x, radius_y, color):
        Ellipse.__init__(self, xm, ym, radius_x, radius_y)
        self.color = color

    def draw(self, surface):
        """Draw Ellipse to a given surface

        :type surface: _Surface
        """
        draw.ellipse(surface, self.color, self.rect)


class FilledPolygon(Polygon):
    """A class to represent a polygon with color in two-dimensional space."""

    def __init__(self, points, color):
        """Initiate Polygon object, inheriting from PointsRect class.

        :type x: float
        :type y: float
        :type points: list of Point or tuple of Point or list of (float, float) or tuple of (float, float)
        :param color: RGB color
        :type color: _Color or (int, int, int)
        """
        super().__init__(points)
        self.color = color

    def draw(self, surface):
        """Draw Polygon to a given surface.

        :type surface: _Surface
        """
        draw.polygon(surface, self.color, self.points)


class LineRect(FilledRect):
    """A class to represent a lined rectangle with color and thickness in two-dimensional space."""

    def __init__(self, x, y, width, height, color, linewidth):
        """Initiate LineRect object, inheriting from Rectangle class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type thickness: int
        """
        super().__init__(x, y, width, height, color)
        self.linewidth = linewidth

    def draw(self, surface):
        """Draw LineRect to a given surface.

        :type surface: _Surface
        """
        draw.rect(surface, self.color, ((self.x, self.y), (self.width, self.linewidth)))
        draw.rect(surface, self.color, ((self.x, self.y2 - self.linewidth), (self.width, self.linewidth)))
        draw.rect(surface, self.color, ((self.x, self.y), (self.linewidth, self.height)))
        draw.rect(surface, self.color, ((self.x2 - self.linewidth, self.y), (self.linewidth, self.height)))


class LineCircle(FilledCircle):
    """A class to represent a lined circle with color and thickness in two-dimensional space."""

    def __init__(self, xm, ym, radius, color, linewidth):
        """Initiate LineCircle object, inheriting from Circle class.

        :type x: float
        :type y: float
        :type radius: float
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type thickness: int
        """
        super().__init__(xm, ym, radius, color)
        self.linewidth = linewidth

    def draw(self, surface):
        """Draw LineCircle to a given surface.

        :type surface: _Surface
        """
        draw.circle(surface, self.color, self.pos_m, self.radius, self.linewidth)


class LineEllipse(FilledEllipse):
    """A class to represent a lined ellipse with color and thickness in two-dimensional space."""

    def __init__(self, xm, ym, radius_x, radius_y, color, linewidth):
        """Initiate LineEllipse object, inheriting from Ellipse class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type linewidth: int
        """
        super().__init__(xm, ym, radius_x, radius_y, color)
        self.linewidth = linewidth

    def draw(self, surface):
        """Draw LineEllipse to a given surface.

        :type surface: _Surface
        """
        draw.ellipse(surface, self.color, self.rect, self.linewidth)


class LinePolygon(FilledPolygon):
    """A class to represent a lined polygon with color and thickness in two-dimensional space."""

    def __init__(self, points, color, linewidth):
        """Initiate LinePolygon object, inheriting from FilledPolygon class.

        :type x: float
        :type y: float
        :type points: list of Point or tuple of Point or list of (float, float) or tuple of (float, float)
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type linewidth: int
        """
        super().__init__(points, color)
        self.linewidth = linewidth

    def draw(self, surface):
        """Draw LinePolygon to a given surface.

        :type surface: _Surface
        """
        draw.polygon(surface, self.color, self.points, self.linewidth)


class _TextObject(Surface):
    """A class to represent a text displaying surface with no coordinates."""

    def __init__(self, content, color, font_name, pt, bold=False, italic=False, underline=False):
        """Initiate TextObject object, inheriting from Surface class.

        :param content: text to display
        :type content: str
        :param color: RGB text color
        :type color: _Color or (int, int, int)
        :type font_name: str
        :type pt: int
        :type bold: bool
        :type italic: bool
        :type underline: bool
        """
        self.content = content
        self.color = color
        self.pt = pt
        self.font_name = font_name
        self.font = load_font(self.font_name, self.pt, bold, italic, underline)

        surface = self.font.render(self.content, True, self.color)
        Surface.__init__(self, (surface.get_width(), surface.get_height()), SRCALPHA)
        Surface.blit(self, surface, (0, 0))

    def _update_font(self, bold, italic, underline):
        """Reload font object when any of its properties are changed.

        :type bold: bool
        :type italic: bool
        :type underline: bool
        """
        self.font = load_font(self.font_name, self.pt, bold, italic, underline)

    def _update_content(self):
        """Reload own surface to process any updates in content, color, font or pt."""
        surface = self.font.render(self.content, True, self.color)
        Surface.__init__(self, (surface.get_width(), surface.get_height()), SRCALPHA)
        self.blit(surface, (0, 0))

    def set_color(self, color):
        """Set color to a given value.

        :param color: RGB color
        :type color: _Color or (int, int, int)
        """
        self.color = color
        self._update_content()

    def set_content(self, content):
        """Set content to a given value.

        :param content: text to display
        :type content: str
        """
        self.content = content
        self._update_content()

    def set_pt(self, pt):
        """Set font size to a given value.

        :type pt: int
        """
        self.pt = pt
        self._update_font(self.font.get_bold(), self.font.get_italic(), self.font.get_underline())
        self._update_content()

    def set_font(self, font_name):
        """Set font to a given value.

        :type font_name: str
        """
        self.font_name = font_name
        self._update_font(self.font.get_bold(), self.font.get_italic(), self.font.get_underline())
        self._update_content()

    def set_bold(self, bold):
        """Set bold True or False.

        :type bold: bool
        """
        self._update_font(bold, self.font.get_italic(), self.font.get_underline())
        self._update_content()

    def set_italic(self, italic):
        """Set italic True or False.

        :type italic: bool
        """
        self._update_font(self.font.get_bold(), italic, self.font.get_underline())
        self._update_content()

    def set_underline(self, underline):
        """Set underline True or False.

        :type underline: bool
        """
        self._update_font(self.font.get_bold(), self.font.get_italic(), underline)
        self._update_content()

    def __repr__(self):
        """Return repr(self)."""
        return represent("content color pt font_name bold italic underline", self.content, self.color, self.pt,
                         self.font_name, self.font.get_bold(), self.font.get_italic(), self.font.get_underline())

    @staticmethod
    def from_tuple(font_name, pt, attributes):
        """Create TextObject object from tuple of attributes or default values.

        Assume certain values as default, then check if attributes contains any values that deviate from this. These
        are content (""), color (Color(0, 0, 0)), bold (False), italic (False), underline (False). If so desired,
        the default values stored in the Default class can be changed beforehand to avoid adding those as attributes.

        :type font_name: str
        :type pt: int
        :param attributes: list of attributes containing values that deviate from default values
        :type attributes: list or set or tuple
        :rtype: _TextObject
        """
        content = ""
        color = Default.text_color
        bold = Default.bold
        italic = Default.italic
        underline = Default.underline

        for attribute in attributes:
            if type(attribute) is str:
                content = attribute
            elif type(attribute) is Color:
                color = attribute
            elif isinstance(attribute, TextStyle):
                # A combined style such as TextStyle.BOLD | TextStyle.ITALIC sets several at once.
                bold = bold or TextStyle.BOLD in attribute
                italic = italic or TextStyle.ITALIC in attribute
                underline = underline or TextStyle.UNDERLINE in attribute

        return _TextObject(content, color, font_name, pt, bold, italic, underline)


class Text(SurfaceRect):
    """A class to represent a text object displaying surface in two-dimensional space."""

    def __init__(self, x, y, pt, font_name, text_list):
        """Initiate Text object, inheriting from SurfaceRect class.

        :type x: float
        :type y: float
        :type font_name: str
        :type pt: int
        :param text_list: list of lists attributes containing content and any properties deviating from default values
        :type text_list: list or set or tuple
        """
        SurfaceRect.__init__(self, x, y, 0, 0)
        self.text_objects = list()
        self.pt = pt
        self.font_name = font_name
        self.font = load_font(self.font_name, self.pt)

        for text in text_list:
            self.text_objects.append(_TextObject.from_tuple(self.font_name, self.pt, text))
        self._update_surface()

    def _update_surface(self):
        """Reset the width and the height, clear the surface and redraw all text objects on self."""
        width = sum(text.get_width() for text in self.text_objects)
        height = self.font.get_height()

        if width != self.width or height != self.height:
            Rect.set_width(self, width)
            Rect.set_height(self, height)
            self._update_surface_type()

        SurfaceRect.fill(self, Color(0, 0, 0, 0))
        x = 0
        for text in self.text_objects:
            SurfaceRect.blit(self, text, (x, 0))
            x += text.get_width()

    def _update_font(self):
        """Reload the font and all the text objects."""
        self.font = load_font(self.font_name, self.pt)
        for text in self.text_objects:
            text.set_font(self.font_name)
            text.set_pt(self.pt)

    def set_color(self, color, *index):
        """Set color to various TextObjects according to given indexes.

        If no indexes are given, the first object in the text list will be chosen. Else, the function cycles through
        all indexes, and changes objects from indexes from the text list accordingly.

        :param color: RGB text color
        :type color: _Color
        :param index: index in text list
        :type index: int
        """
        if len(index) == 0:
            for text in self.text_objects:
                text.set_color(color)
        else:
            for i in index:
                self.text_objects[i].set_color(color)
        self._update_surface()

    def set_content(self, content, *index):
        """Set content to various TextObjects according to given indexes.

        If no indexes are given, the first object in the text list will be chosen. Else, the function cycles through
        all indexes, and changes objects from indexes from the text list accordingly.

        :param content: TextObject content
        :type content: str
        :type index: int
        """
        if len(index) == 0:
            for text in self.text_objects:
                text.set_content(content)
        else:
            for i in index:
                self.text_objects[i].set_content(content)
        self._update_surface()

    def set_bold(self, bold, *index):
        """Set bold to various TextObjects according to given indexes.

        If no indexes are given, the first object in the text list will be chosen. Else, the function cycles through
        all indexes, and changes objects from indexes from the text list accordingly.

        :type bold: bool
        :type index: int
        """
        if len(index) == 0:
            for text in self.text_objects:
                text.set_bold(bold)
        else:
            for i in index:
                self.text_objects[i].set_bold(bold)
        self._update_surface()

    def set_italic(self, italic, *index):
        """Set italic to various TextObjects according to given indexes.

        If no indexes are given, the first object in the text list will be chosen. Else, the function cycles through
        all indexes, and changes objects from indexes from the text list accordingly.

        :type italic: bool
        :type index: int
        """
        if len(index) == 0:
            for text in self.text_objects:
                text.set_italic(italic)
        else:
            for i in index:
                self.text_objects[i].set_italic(italic)
        self._update_surface()

    def set_underline(self, underline, *index):
        """Set underline to various TextObjects according to given indexes.

        If no indexes are given, the first object in the text list will be chosen. Else, the function cycles through
        all indexes, and changes objects from indexes from the text list accordingly.

        :type underline: bool
        :type index: int
        """
        if len(index) == 0:
            for text in self.text_objects:
                text.set_underline(underline)
        else:
            for i in index:
                self.text_objects[i].set_underline(underline)
        self._update_surface()

    def set_pt(self, pt):
        """Set font size to a given value.

        :type pt: int
        """
        self.pt = pt
        self._update_font()
        self._update_surface()

    def set_font(self, font_name):
        """Set font to a given value.

        :type font_name: str
        """
        self.font_name = font_name
        self._update_font()
        self._update_surface()

    def __getitem__(self, item):
        """Get certain TextObject depending on the index.

        :type item: int
        :rtype: TextObject
        """
        return self.text_objects[item]

    def __iter__(self):
        """Initiate iteration sequence.

        :rtype: Polygon
        """
        self.__index = 0
        return self

    def __len__(self):
        """Return length of text_objects.

        :rtype: int
        """
        return len(self.text_objects)

    def __next__(self):
        """Progress iteration sequence.

        :rtype: Text
        """
        if self.__index < len(self.text_objects):
            text_object = self.text_objects[self.__index]
            self.__index += 1
            return text_object
        self._update_surface()
        raise StopIteration

    def __repr__(self):
        """Return repr(self)."""
        return represent("x y width height pt font_name", self.x, self.y, self.width, self.height, self.pt,
                         self.font_name)
