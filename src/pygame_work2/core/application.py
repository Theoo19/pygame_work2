from pygame import (VIDEORESIZE, QUIT, MOUSEBUTTONUP, MOUSEBUTTONDOWN, KEYDOWN, KEYUP, K_F4, K_F5, K_LALT, K_RALT,
                    get_init as pg_get_init, init as pg_init, quit as pg_quit, event as pg_event)
from pygame.time import Clock

from ..common.constants import Default
from .controls.binders import EventFuncBinder
from .controls.devices import Mouse, Keyboard

__all__ = ["Application"]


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
        self.clock = Clock()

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

        self.keyboard.append_binds_down(self.event_toggle_fullscreen, K_F5)

    def event_quit(self, *events):
        self.scene.running = False
        self.running = False

    def _update_layout(self):
        # Use the size of the display, as it can differ from the requested size because of its min and max size
        if self.scene is not None: self.scene.update_layout(self.display.width, self.display.height)

    def event_video_resize(self, event):
        # In fullscreen the event holds the fullscreen size, which shouldn't replace the windowed size
        if not self.display.fullscreen: self.display.set_size(event.w, event.h)
        self._update_layout()

    def event_toggle_fullscreen(self, *events):
        self.display.toggle_fullscreen()
        self._update_layout()

    def start(self):
        self.running = True
        if not pg_get_init(): pg_init()

    def end(self):
        self.running = False
        pg_quit()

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
                self.events.update(*pg_event.get())

                self.scene.tick()
                self.scene.draw(self.display.surface)

                self.display.flip()
                self.clock.tick(self.ticks)

            self.scene.on_exit()
            self.switch_scenes()

        self.end()
