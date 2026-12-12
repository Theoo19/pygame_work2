from enum import Flag, IntEnum, auto

import pygame
from pygame import Color

__all__ = [
    "MouseButton",
    "InputState",
    "Align",
    "Axis",
    "TextStyle",
    "Default",
    "CharacterType",
    "ButtonState",
]

class InputState(IntEnum):
    DOWN = 0
    UP = 1
    PRESSED = 2


class MouseButton(IntEnum):
    """Mouse buttons, numbered like pygame's MOUSEBUTTONDOWN / MOUSEBUTTONUP event.button values."""

    LEFT = pygame.BUTTON_LEFT
    MIDDLE = pygame.BUTTON_MIDDLE
    RIGHT = pygame.BUTTON_RIGHT

    SCROLL_UP = pygame.BUTTON_WHEELUP
    SCROLL_DOWN = pygame.BUTTON_WHEELDOWN

    X1 = pygame.BUTTON_X1
    X2 = pygame.BUTTON_X2


class Align(IntEnum):
    """Layout modes for x_mode and y_mode, converted to layout objects by LayoutDefault.from_variable.

    Plain ints with the same values (such as 0 for DEFAULT) are still accepted.
    """

    DEFAULT = 0

    LEFT = 1
    RIGHT = 2
    TOP = 3
    BOTTOM = 4

    MIDDLE_X = 5
    MIDDLE_Y = 6
    MIDDLE = 7

    FILL = 8


class Axis(IntEnum):
    X = 0
    Y = 1


class TextStyle(Flag):
    """Text styles for the attribute tuples of Text. Combine them with |, such as TextStyle.BOLD | TextStyle.ITALIC."""

    BOLD = auto()
    ITALIC = auto()
    UNDERLINE = auto()


class Default:
    """A class to store constants about default shape values."""

    pt = 30
    font = "Arial"
    text_color = Color(0, 0, 0)
    bold = False
    italic = False
    underline = False

    rect_width = 120
    rect_height = 50
    circle_radius = 50

    shape_color1 = Color(50, 170, 230)
    shape_color2 = Color(160, 50, 100)
    shape_color3 = Color(160, 160, 160)

    background_color = Color(250, 250, 250)

    ticks = 60


class CharacterType(IntEnum):
    """Character types a writing box accepts.

    ALPHA: abcdefghijklmnopqrstuvwxyz
    NUMERIC: 0123456789
    """

    NONE = -1
    ALL = 0
    ALPHA = 1
    NUMERIC = 2


class ButtonState(IntEnum):
    """Button states. DEFAULT, HOVER and CLICK are also used as indexes into a button's list of state surfaces."""

    NONE = -1
    DEFAULT = 0
    HOVER = 1
    CLICK = 2
