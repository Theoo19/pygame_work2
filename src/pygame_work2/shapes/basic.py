from pygame import draw

from ..geometry.shapes import Rect, Line, Circle, Ellipse, Polygon

__all__ = [
    "StyleShape",
    "Entity",
    "StyleRect",
    "StyleEllipse",
    "StyleCircle",
    "StyleLine",
    "StylePolygon",
]




class Entity:
    __slots__ = ()

    def tick(self, application): ...

    def draw(self, surface): ...


class StyleShape(Entity):
    def __init__(self, style):
        self._style = style
        self._on_restyle()

    def _draw_fill(self, surface): ...
    def _draw_outline(self, surface): ...

    def _on_restyle(self): ...

    def set_style(self, style):
        self._style = style
        self._on_restyle()

    @property
    def style(self): return self._style
    @style.setter
    def style(self, value): self.set_style(value)

    def draw(self, surface):
        if self.style.fill is not None: self._draw_fill(surface)
        if self.style.outline is not None: self._draw_outline(surface)


class StyleRect(Rect, StyleShape):
    def __init__(self, x, y, width, height, style):
        Rect.__init__(self, x, y, width, height)
        StyleShape.__init__(self, style)

    def _draw_fill(self, surface):
        draw.rect(surface, self.style.fill, self._bounds(), border_radius=self.style.border_radius)

    def _draw_outline(self, surface):
        draw.rect(surface, self.style.outline, self._bounds(), self.style.linewidth,
                  border_radius=self.style.border_radius)


class StyleEllipse(Ellipse, StyleShape):
    def __init__(self, xm, ym, x_radius, y_radius, style):
        Ellipse.__init__(self, xm, ym, x_radius, y_radius)
        StyleShape.__init__(self, style)

    def _draw_fill(self, surface):
        draw.ellipse(surface, self.style.fill, self._bounds())

    def _draw_outline(self, surface):
        draw.ellipse(surface, self.style.outline, self._bounds(), self.style.linewidth)


class StyleCircle(Circle, StyleShape):
    def __init__(self, xm, ym, radius, style):
        Circle.__init__(self, xm, ym, radius)
        StyleShape.__init__(self, style)

    def _draw_fill(self, surface):
        draw.aacircle(surface, self.style.fill, self._pos_m, self.radius)

    def _draw_outline(self, surface):
        draw.aacircle(surface, self.style.outline, self._pos_m, self.radius, self.style.linewidth)


class StyleLine(Line, StyleShape):
    def __init__(self, x1, y1, x2, y2, style):
        Line.__init__(self, x1, y1, x2, y2)
        StyleShape.__init__(self, style)

    def _draw_outline(self, surface):
        draw.aaline(surface, self.style.outline, self._points[0], self._points[1], self.style.linewidth)


class StylePolygon(Polygon, StyleShape):
    def __init__(self, points, style):
        Polygon.__init__(self, points)
        StyleShape.__init__(self, style)

    def _draw_fill(self, surface):
        draw.polygon(surface, self.style.fill, self._points)

    def _draw_outline(self, surface):
        draw.polygon(surface, self.style.outline, self._points, self.style.linewidth)
