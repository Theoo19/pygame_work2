import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from pygame_work2.common import constants
from pygame_work2.common.constants import Align, ButtonState, CharacterType, MouseButton, TextStyle
from pygame_work2.layout import Default as LayoutDefault, Fill as LayoutFill, MiddleX as LayoutMiddle
from pygame_work2.core.controls.devices import Mouse
from pygame_work2.shapes.surface import _TextObject


def test_mouse_buttons_match_pygame_event_values():
    assert MouseButton.LEFT == pygame.BUTTON_LEFT == 1
    assert MouseButton.SCROLL_UP == pygame.BUTTON_WHEELUP
    assert MouseButton.SCROLL_DOWN == pygame.BUTTON_WHEELDOWN


def test_scroll_direction():
    Mouse.update_button_down(pygame.BUTTON_WHEELUP)
    assert Mouse.scroll == 1
    Mouse.update_button_down(pygame.BUTTON_WHEELDOWN)
    assert Mouse.scroll == -1
    Mouse.scroll = 0


def test_align_accepts_enum_and_plain_ints():
    assert type(LayoutDefault.from_variable(Align.MIDDLE, None)) is LayoutMiddle
    assert type(LayoutDefault.from_variable(3, None)) is LayoutMiddle
    assert type(LayoutDefault.from_variable(0, None)) is LayoutDefault
    assert type(LayoutDefault.from_variable(Align.FILL, None)) is LayoutFill


def test_button_state_works_as_list_index():
    assert ["default", "hover", "click"][ButtonState.HOVER] == "hover"
    assert ButtonState.NONE == -1


def test_character_type_values():
    assert CharacterType.ALL == 0
    assert list(CharacterType) == [CharacterType.NONE, CharacterType.ALL, CharacterType.ALPHA, CharacterType.NUMERIC]


def test_text_styles_can_be_combined():
    text = _TextObject.from_tuple("Arial", 20, ["Hello", TextStyle.BOLD | TextStyle.ITALIC])
    assert text.font.get_bold()
    assert text.font.get_italic()
    assert not text.font.get_underline()


def test_text_styles_can_be_given_separately():
    text = _TextObject.from_tuple("Arial", 20, ["Hello", TextStyle.UNDERLINE, TextStyle.BOLD])
    assert text.font.get_bold()
    assert text.font.get_underline()
    assert not text.font.get_italic()


def test_old_key_type_constants_are_gone():
    assert not hasattr(constants, "KeyType")
    assert not hasattr(constants, "Format")
