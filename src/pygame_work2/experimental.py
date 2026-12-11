from .mathematics.shapes import Box
from pygame import Surface, SRCALPHA
from pygame.transform import smoothscale

__all__ = ["Image"]


class Image(Box, Surface):
    def __init__(self, x, y, width, height, original_surface):
        self.original_surface = original_surface
        Box.__init__(self, x, y, width, height)
        Surface.__init__(self, (self.width, self.height), SRCALPHA)
        self._update_surface()

    def _update_surface_type(self):
        Surface.__init__(self, (self.width, self.height), SRCALPHA)

    def _update_surface(self):
        surface = smoothscale(self.original_surface, (int(self.width), int(self.height)))
        self._update_surface_type()
        self.blit(surface, (0, 0))

    def set_width(self, width):
        Box.set_width(self, width)
        self._update_surface()

    def set_height(self, height):
        Box.set_height(self, height)
        self._update_surface()

    def draw(self, surface):
        surface.blit(self, (self.x, self.y))
