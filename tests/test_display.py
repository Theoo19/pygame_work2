import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from math import inf

import pygame
import pytest
from pygame import Vector2

from pygame_work2.core.application import Application
from pygame_work2.core.output.display import Display


class FakeScene:
    def __init__(self):
        self.sizes = []

    def update_layout(self, width, height): self.sizes.append((width, height))


@pytest.fixture(autouse=True)
def init_pygame():
    pygame.init()
    yield
    pygame.quit()


def make(*args, **kwargs):
    """Create a display of 600 by 500 with an application and a scene that stores the sizes it's aligned to."""
    display = Display(600, 500, *args, resizable=True, **kwargs)
    application = Application(display)
    application.scene = FakeScene()
    return display, application, application.scene


def resize_event(width, height):
    return pygame.event.Event(pygame.VIDEORESIZE, w=width, h=height, size=(width, height))


def test_size_properties():
    display = Display(600, 500)
    assert display.size == Vector2(600, 500)
    assert display.min_size == Vector2(0, 0)
    assert tuple(display.max_size) == (inf, inf)
    assert tuple(display.rect) == (0, 0, 600, 500)

    display.size = 300, 200
    assert (display.width, display.height) == (300, 200)
    assert isinstance(display.width, int) and isinstance(display.height, int)


def test_width_and_height_are_set_separately():
    display = Display(600, 500)
    display.width = 300
    assert display.size == Vector2(300, 500)
    display.height = 200
    assert display.size == Vector2(300, 200)


def test_returned_sizes_are_copies():
    display = Display(600, 500, min_width=100, min_height=100)
    display.min_size.x = 900
    display.size.x = 900
    assert display.min_width == 100
    assert display.width == 600


def test_size_is_clamped():
    display = Display(600, 500, min_width=200, min_height=100, max_width=800, max_height=700)
    display.set_size(10, 10)
    assert display.size == Vector2(200, 100)
    display.set_size(1000, 1000)
    assert display.size == Vector2(800, 700)


def test_changing_limits_updates_size():
    display = Display(600, 500)
    display.min_width = 700
    assert display.size == Vector2(700, 500)
    display.min_height = 550
    assert display.size == Vector2(700, 550)

    display.min_size = 0, 0
    display.max_width = 400
    assert display.size == Vector2(400, 550)
    display.max_height = 300
    assert display.size == Vector2(400, 300)


def test_resize_event_in_fullscreen_keeps_windowed_size():
    display, application, scene = make(fullscreen_width=1920, fullscreen_height=1080)
    application.event_toggle_fullscreen()
    application.event_video_resize(resize_event(1920, 1080))
    assert display.size == Vector2(1920, 1080)

    application.event_toggle_fullscreen()
    assert display.size == Vector2(600, 500)


def test_toggle_fullscreen_updates_layout():
    display, application, scene = make(fullscreen_width=1920, fullscreen_height=1080)
    application.event_toggle_fullscreen()
    application.event_toggle_fullscreen()
    assert scene.sizes == [(1920, 1080), (600, 500)]


def test_resize_event_updates_layout_with_clamped_size():
    display, application, scene = make(min_width=400, min_height=300)
    application.event_video_resize(resize_event(100, 100))
    assert display.size == Vector2(400, 300)
    assert scene.sizes == [(400, 300)]
