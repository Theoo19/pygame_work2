from .logic.constants import Default
from .logic.timeline import TimeLine

__all__ = ["Scene"]


class Scene:
    def __init__(self):
        self.application = None
        self.running = False
        self.timeline = TimeLine()

        self.background_color = Default.background_color

        self.shapes = list()
        self.layouts = list()

    def on_enter(self):
        self.running = True
        self.update_layout(self.application.display.width, self.application.display.height)

    def on_exit(self):
        self.running = False

    def update(self):
        self.timeline.update()
        for shape in self.shapes: shape.update(self.application)

    def draw(self, surface):
        surface.fill(self.background_color)
        for shape in self.shapes: shape.draw(surface)

    def update_layout(self, width, height):
        for layout in self.layouts: layout.align(width, height)

    def set_application(self, application):
        self.application = application

    def set_next_scene(self, scene):
        self.application.set_next_scene(scene)
