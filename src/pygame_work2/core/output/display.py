from pygame import display, RESIZABLE, FULLSCREEN, NOFRAME, SRCALPHA, Surface, Color, Vector2, FRect
from pygame.image import load
from math import inf

from ...common.utils import clamp

__all__ = ["Display"]


class Display:
    def __init__(self, width, height, fullscreen_width=0, fullscreen_height=0,
                 min_width=0, min_height=0, max_width=inf, max_height=inf,
                 caption="", icon_caption="", icon_surface=None,
                 resizable=False, fullscreen=False, no_frame=False):
        self._min_size = Vector2(min_width, min_height)
        self._max_size = Vector2(max_width, max_height)
        self._size = self._clamp_size(width, height)
        self._fullscreen_size = Vector2(fullscreen_width, fullscreen_height)

        self._caption = caption
        self._icon_caption = icon_caption
        self._icon_surface = icon_surface

        self._resizable = resizable
        self._fullscreen = fullscreen
        self._no_frame = no_frame

        self._flags = None
        self._surface = None

        self._update_caption()
        if self._icon_surface is None:
            self.clear_icon_surface()
        else:
            self._update_icon_surface()
        self._update_flags()

    def _clamp_size(self, width, height):
        return Vector2(clamp(width, self._min_size.x, self._max_size.x),
                       clamp(height, self._min_size.y, self._max_size.y))

    def _update_caption(self):
        display.set_caption(self._caption, self._icon_caption)

    def _update_icon_surface(self):
        display.set_icon(self._icon_surface)

    def _update_surface(self):
        size = self._fullscreen_size if self._fullscreen else self._size
        self._surface = display.set_mode(size, self._flags)

    def _update_flags(self):
        self._flags = ((RESIZABLE if self._resizable else 0) |
                       (FULLSCREEN if self._fullscreen else 0) |
                       (NOFRAME if self._no_frame else 0))
        self._update_surface()

    def _update_size_limits(self):
        if self._clamp_size(*self._size) != self._size: self.set_size(*self._size)

    def set_size(self, width, height):
        self._size = self._clamp_size(width, height)
        if not self._fullscreen: self._update_surface()

    def set_width(self, width): self.set_size(width, self._size.y)

    def set_height(self, height): self.set_size(self._size.x, height)

    def set_min_size(self, width, height):
        self._min_size.update(width, height)
        self._update_size_limits()

    def set_min_width(self, width): self.set_min_size(width, self._min_size.y)

    def set_min_height(self, height): self.set_min_size(self._min_size.x, height)

    def set_max_size(self, width, height):
        self._max_size.update(width, height)
        self._update_size_limits()

    def set_max_width(self, width): self.set_max_size(width, self._max_size.y)

    def set_max_height(self, height): self.set_max_size(self._max_size.x, height)

    def set_caption(self, caption):
        self._caption = caption
        self._update_caption()

    def set_icon_caption(self, icon_caption):
        self._icon_caption = icon_caption
        self._update_caption()

    def set_icon_surface(self, surface):
        self._icon_surface = surface
        self._update_icon_surface()

    def load_icon_surface(self, file):
        self.set_icon_surface(load(file))

    def clear_icon_surface(self):
        surface = Surface((32, 32), SRCALPHA)
        surface.fill(Color(255, 255, 255, 1))
        self.set_icon_surface(surface)

    def set_resizable(self, resizable):
        if self._resizable != resizable:
            self._resizable = resizable
            self._update_flags()

    def set_fullscreen(self, fullscreen):
        if self._fullscreen != fullscreen:
            self._fullscreen = fullscreen
            self._update_flags()

    def set_no_frame(self, no_frame):
        if self._no_frame != no_frame:
            self._no_frame = no_frame
            self._update_flags()

    def toggle_resizable(self): self.set_resizable(not self._resizable)

    def toggle_fullscreen(self): self.set_fullscreen(not self._fullscreen)

    def toggle_no_frame(self): self.set_no_frame(not self._no_frame)

    @property
    def width(self): return self._surface.get_width()
    @width.setter
    def width(self, value): self.set_width(value)

    @property
    def height(self): return self._surface.get_height()
    @height.setter
    def height(self, value): self.set_height(value)

    @property
    def size(self): return Vector2(self._surface.get_size())
    @size.setter
    def size(self, value): self.set_size(*value)

    @property
    def rect(self): return FRect((0, 0), self._surface.get_size())

    @property
    def min_width(self): return self._min_size.x
    @min_width.setter
    def min_width(self, value): self.set_min_width(value)

    @property
    def min_height(self): return self._min_size.y
    @min_height.setter
    def min_height(self, value): self.set_min_height(value)

    @property
    def min_size(self): return self._min_size.copy()
    @min_size.setter
    def min_size(self, value): self.set_min_size(*value)

    @property
    def max_width(self): return self._max_size.x
    @max_width.setter
    def max_width(self, value): self.set_max_width(value)

    @property
    def max_height(self): return self._max_size.y
    @max_height.setter
    def max_height(self, value): self.set_max_height(value)

    @property
    def max_size(self): return self._max_size.copy()
    @max_size.setter
    def max_size(self, value): self.set_max_size(*value)

    @property
    def caption(self): return self._caption
    @caption.setter
    def caption(self, value): self.set_caption(value)

    @property
    def icon_caption(self): return self._icon_caption
    @icon_caption.setter
    def icon_caption(self, value): self.set_icon_caption(value)

    @property
    def icon_surface(self): return self._icon_surface
    @icon_surface.setter
    def icon_surface(self, value): self.set_icon_surface(value)

    @property
    def resizable(self): return self._resizable
    @resizable.setter
    def resizable(self, value): self.set_resizable(value)

    @property
    def fullscreen(self): return self._fullscreen
    @fullscreen.setter
    def fullscreen(self, value): self.set_fullscreen(value)

    @property
    def no_frame(self): return self._no_frame
    @no_frame.setter
    def no_frame(self, value): self.set_no_frame(value)

    @property
    def surface(self): return self._surface

    @staticmethod
    def flip():
        if display.get_active(): display.flip()

    @staticmethod
    def update(rects):
        if display.get_active(): display.update(rects)
