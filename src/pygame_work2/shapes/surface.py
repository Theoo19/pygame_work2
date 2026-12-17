from pygame import Surface, SRCALPHA, image

from ..geometry.collide.point import surface as point_surface
from ..geometry.shapes import Rect
from .basic import Entity

__all__ = ["SurfaceShape", "SurfaceRect"]


class SurfaceShape(Entity):
    def __init__(self, surface):
        self._surface = surface
        self._on_resurface()

    def _on_resurface(self): ...

    def _replace_surface(self, surface):
        # Takes over the surface without copying, so only for surfaces nothing else uses
        self._surface = surface
        self._on_resurface()

    def set_surface(self, surface): self._replace_surface(surface.copy())

    @property
    def surface(self): return self._surface
    @surface.setter
    def surface(self, value): self.set_surface(value)


class SurfaceRect(Rect, SurfaceShape):
    def __init__(self, x, y, width, height):
        Rect.__init__(self, x, y, width, height)
        SurfaceShape.__init__(self, Surface((width, height), SRCALPHA))

    def _surface_fits(self):
        return self.surface.get_size() == (int(self.width), int(self.height))

    def _on_resurface(self):
        if not self._surface_fits(): self.set_size(*self.surface.get_size())

    def _on_reshape(self):
        if not self._surface_fits():
            surface = Surface(self.size, SRCALPHA)
            surface.blit(self._surface, (0, 0))
            self._replace_surface(surface)

    def collide_point(self, pos): return point_surface(pos, self)

    def draw(self, surface):
        surface.blit(self._surface, self.pos)

    @classmethod
    def from_surface(cls, x, y, surface):
        shape = cls(x, y, surface.get_width(), surface.get_height())
        shape.surface.blit(surface, (0, 0))
        return shape

    @classmethod
    def from_file(cls, x, y, file):
        return cls.from_surface(x, y, image.load(file))
