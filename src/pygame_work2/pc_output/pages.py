from ..logic.timeline import TimeLine
from .display import Display
from ..pc_input.mouse import Mouse
from ..pc_input.events import Events
from ..pc_input.keyboard import Keyboard
from ..logic.constants import Default
from ..logic.timing import Time
import pygame
from pygame import VIDEORESIZE, QUIT, MOUSEBUTTONUP, MOUSEBUTTONDOWN, KEYDOWN, KEYUP, K_F4, K_LALT, K_RALT
from pygame.time import Clock

__all__ = ["Page", "Application"]


class _ShapeList:
    def __init__(self, shapes, layouts):
        self.__shapes = shapes
        self.layouts = layouts
        self.__loop_behavior_shapes = list()

        self.__reload_loop_behavior_shapes()

    def __reload_loop_behavior_shapes(self):
        self.__loop_behavior_shapes = list(shape for shape in self.__shapes if hasattr(shape, "loop_behavior"))

    def __append_shape_update(self, shape):
        if hasattr(shape, "loop_behavior"):
            self.__loop_behavior_shapes.append(shape)

    def get_loop_behavior_shapes(self):
        return self.__loop_behavior_shapes

    def append_shape(self, shape):
        self.__shapes.append(shape)
        self.__append_shape_update(shape)

    def append_layout(self, layout):
        self.layouts.append(layout)

    def clear(self):
        self.__shapes.clear()
        self.layouts.clear()
        self.__loop_behavior_shapes.clear()

    def count(self, shape):
        return self.__shapes.count(shape)

    def extend(self, shapes):
        self.__shapes.extend(shapes)
        self.__loop_behavior_shapes.extend(shape for shape in shapes if hasattr(shape, "loop_behavior"))

    def index(self, shape):
        return self.__shapes.index(shape)

    def insert(self, index, shape):
        self.__shapes.insert(index, shape)
        self.__append_shape_update(shape)

    def pop(self, index):
        self.__shapes.pop(index)
        self.__reload_loop_behavior_shapes()

    def remove(self, shape):
        self.__shapes.remove(shape)
        self.__reload_loop_behavior_shapes()

    def reverse(self):
        self.__shapes.reverse()
        self.__loop_behavior_shapes.reverse()

    def sort(self):
        pass

    def __len__(self):
        return len(self.__shapes)

    def __getitem__(self, key):
        return self.__shapes[key]

    def __setitem__(self, key, value):
        self.__shapes[key] = value
        self.__reload_loop_behavior_shapes()

    def __delitem__(self, key):
        pass

    def __iter__(self):
        self.__index = 0
        return self

    def __next__(self):
        if self.__index < len(self.__shapes):
            shape = self.__shapes[self.__index]
            self.__index += 1
            return shape
        else:
            raise StopIteration


class Page:
    def __init__(self, name, shapes, layouts, **variables):
        self.name = name
        self.shapes = _ShapeList(shapes, layouts)
        self.layouts = list()
        self.variables = variables
        self.running = False
        self.background_color = Default.background_color
        self.timeline = TimeLine()

    def init(self):
        self.update_layouts()

    def loop(self):
        while self.running:
            Display.fill(self.background_color)
            for shape in self.shapes.get_loop_behavior_shapes():
                shape.loop_behavior()
            for shape in self.shapes:
                shape.draw(Display.surface)
            self.loop_function()
            self.timeline.update()
            Application.update()

    def quit(self):
        pass

    def loop_function(self):
        pass

    def start(self):
        self.running = True

    def stop(self):
        self.running = False

    def set_shapes(self, shapes):
        self.shapes = _ShapeList(shapes)

    def update_layouts(self):
        Display.update_shapes_layout(self.shapes.layouts)

    def __getitem__(self, item):
        return self.variables[item]


class Application:
    pages = dict()
    selected_name = None
    selected_page = None
    running = True
    clock = Clock()
    ticks = Default.ticks

    @staticmethod
    def init(page_name, ticks=Default.ticks):
        if not pygame.get_init():
            pygame.init()
        Application.set_ticks(ticks)
        Application.selected_name = page_name

    @staticmethod
    def quit():
        pygame.quit()

    @staticmethod
    def set_ticks(ticks):
        Application.ticks = ticks
        Time.application_factor = ticks

    @staticmethod
    def set_page(page_name):
        Application.selected_name = page_name
        Application.update_page()

    @staticmethod
    def update_page():
        if hasattr(Application.selected_page, "stop"):
            Application.selected_page.stop()
        Application.selected_page = Application.pages[Application.selected_name]
        if hasattr(Application.selected_page, "start"):
            Application.selected_page.start()

    @staticmethod
    def get_page(page_name):
        return Application.pages[page_name]

    @staticmethod
    def get_current_page():
        return Application.selected_page

    @staticmethod
    def add_page(page, name=None):
        if name is None:
            name = page.name
        Application.pages[name] = page

    @staticmethod
    def add_pages(*pages):
        for page in pages:
            Application.pages[page.name] = page

    @staticmethod
    def update():
        Mouse.update()
        Keyboard.update()
        Display.flip()
        Events.update()
        Application.clock.tick(Application.ticks)

    @staticmethod
    def loop():
        while Application.running:
            Application.update_page()
            Application.selected_page.init()
            Application.selected_page.loop()
            Application.selected_page.quit()

    @staticmethod
    @Events.new(VIDEORESIZE)
    def update_screen(event):
        Display.set_size(event.w, event.h)
        Display.update_shapes_layout(Application.selected_page.shapes.layouts)

    @staticmethod
    @Events.new(QUIT)
    @Keyboard.key_bind_down(K_LALT, K_F4)
    @Keyboard.key_bind_down(K_RALT, K_F4)
    def stop(event=None):
        if hasattr(Application.selected_page, "stop"):
            Application.selected_page.stop()
        Application.running = False

    @staticmethod
    @Events.new(MOUSEBUTTONDOWN)
    def update_mouse_button_down(event):
        Mouse.update_button_down(event.button)

    @staticmethod
    @Events.new(MOUSEBUTTONUP)
    def update_mouse_button_up(event):
        Mouse.update_button_up(event.button)

    @staticmethod
    @Events.new(KEYDOWN)
    def update_keyboard_down(event):
        Keyboard.key_press_down(event)

    @staticmethod
    @Events.new(KEYUP)
    def update_keyboard_up(event):
        Keyboard.key_press_up(event)
