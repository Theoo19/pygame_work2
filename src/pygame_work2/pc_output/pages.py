from pygame import VIDEORESIZE, QUIT, MOUSEBUTTONUP, MOUSEBUTTONDOWN, KEYDOWN, KEYUP, K_F4, K_LALT, K_RALT
import pygame

from ..logic.constants import Default
from ..logic.timeline import TimeLine
from ..controls.binders import EventFuncBinder
from ..controls.devices import Mouse, Keyboard

__all__ = ["Scene", "Application"]


# class _ShapeList:
#     def __init__(self, shapes, layouts):
#         self.__shapes = shapes
#         self.layouts = layouts
#         self.__loop_behavior_shapes = list()
#
#         self.__reload_loop_behavior_shapes()
#
#     def __reload_loop_behavior_shapes(self):
#         self.__loop_behavior_shapes = list(shape for shape in self.__shapes if hasattr(shape, "loop_behavior"))
#
#     def __append_shape_update(self, shape):
#         if hasattr(shape, "loop_behavior"):
#             self.__loop_behavior_shapes.append(shape)
#
#     def get_loop_behavior_shapes(self):
#         return self.__loop_behavior_shapes
#
#     def append_shape(self, shape):
#         self.__shapes.append(shape)
#         self.__append_shape_update(shape)
#
#     def append_layout(self, layout):
#         self.layouts.append(layout)
#
#     def clear(self):
#         self.__shapes.clear()
#         self.layouts.clear()
#         self.__loop_behavior_shapes.clear()
#
#     def count(self, shape):
#         return self.__shapes.count(shape)
#
#     def extend(self, shapes):
#         self.__shapes.extend(shapes)
#         self.__loop_behavior_shapes.extend(shape for shape in shapes if hasattr(shape, "loop_behavior"))
#
#     def index(self, shape):
#         return self.__shapes.index(shape)
#
#     def insert(self, index, shape):
#         self.__shapes.insert(index, shape)
#         self.__append_shape_update(shape)
#
#     def pop(self, index):
#         self.__shapes.pop(index)
#         self.__reload_loop_behavior_shapes()
#
#     def remove(self, shape):
#         self.__shapes.remove(shape)
#         self.__reload_loop_behavior_shapes()
#
#     def reverse(self):
#         self.__shapes.reverse()
#         self.__loop_behavior_shapes.reverse()
#
#     def sort(self):
#         pass
#
#     def __len__(self):
#         return len(self.__shapes)
#
#     def __getitem__(self, key):
#         return self.__shapes[key]
#
#     def __setitem__(self, key, value):
#         self.__shapes[key] = value
#         self.__reload_loop_behavior_shapes()
#
#     def __delitem__(self, key):
#         pass
#
#     def __iter__(self):
#         self.__index = 0
#         return self
#
#     def __next__(self):
#         if self.__index < len(self.__shapes):
#             shape = self.__shapes[self.__index]
#             self.__index += 1
#             return shape
#         else:
#             raise StopIteration


class Scene:
    def __init__(self):
        self.application = None
        self.timeline = TimeLine()

        self.running = False

        self.shapes = list()
        self.background_color = Default.background_color

    def on_enter(self):
        self.running = True
        # self.update_layouts()

    def on_exit(self):
        self.running = False

    def update(self): # TODO fix that loop behavior is automatically fixed in ShapeContainer
        # for shape in self.shapes: shape.loop_behavior()
        self.timeline.update()

    def draw(self, surface):
        surface.fill(self.background_color)
        for shape in self.shapes: shape.draw(surface)

    def update_shapes(self, width, height): pass # TODO fix that shape layout behavior is automatically fixed in ShapeContainer
        # for shape in self.shapes: shape.update_layout(width, height)

    def set_application(self, application):
        self.application = application

    def set_next_scene(self, scene):
        self.application.set_next_scene(scene)


class Application:
    def __init__(self, display, ticks=Default.ticks):
        self.display = display
        self.mouse = Mouse(0, 0)
        self.keyboard = Keyboard()
        self.events = EventFuncBinder()

        self.ticks = ticks

        self.scene = None
        self._next_scene = None

        self.running = False
        self.clock = pygame.time.Clock()

        self._bind_events()

    def _bind_events(self):
        self.events.append(self.event_quit, QUIT)
        self.events.append(self.event_video_resize, VIDEORESIZE)

        self.events.append(self.mouse.update_button_down, MOUSEBUTTONDOWN)
        self.events.append(self.mouse.update_button_up, MOUSEBUTTONUP)

        self.events.append(self.keyboard.update_button_down, KEYDOWN)
        self.events.append(self.keyboard.update_button_up, KEYUP)

        self.keyboard.append_binds_pressed(self.event_quit, K_LALT, K_F4)
        self.keyboard.append_binds_pressed(self.event_quit, K_RALT, K_F4)

    def event_quit(self, *events):
        self.scene.running = False
        self.running = False

    def event_video_resize(self, event):
        self.display.set_size(event.w, event.h)
        if self.scene is not None: self.scene.update_shapes(event.w, event.h)

    def start(self):
        self.running = True
        if not pygame.get_init(): pygame.init()

    def end(self):
        self.running = False
        pygame.quit()

    def set_next_scene(self, scene):
        self._next_scene = scene
        self._next_scene.set_application(self)
        if self.scene is not None: self.scene.running = False

    def switch_scenes(self):
        if self._next_scene is not None:
            self.scene = self._next_scene
            self._next_scene = None
        else:
            self.running = False

    def run(self, first_scene):
        self.start()

        self.set_next_scene(first_scene)
        self.switch_scenes()

        while self.running:
            self.scene.on_enter()

            while self.scene.running:
                self.mouse.update()
                self.keyboard.update()
                self.events.update(*pygame.event.get())

                self.scene.update()
                self.scene.draw(self.display.surface)

                self.display.flip()
                self.clock.tick(self.ticks)

            self.scene.on_exit()
            self.switch_scenes()

        self.end()
