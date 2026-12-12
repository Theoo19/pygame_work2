from enum import Flag, IntEnum, auto

import pygame
from pygame import Color

__all__ = [
    "MouseButton",
    "KeyboardKey",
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


class KeyboardKey(IntEnum):
    """Keyboard keys, equal to pygame's K_* constants and the event.key values of KEYDOWN / KEYUP events.

    Names are pygame's without the K_ prefix, in upper case (K_a is A, K_F4 is F4).
    The number row keys K_0 to K_9 are DIGIT_0 to DIGIT_9, since a name cannot start with a digit.
    Where pygame has two names for one key (K_PRINT and K_PRINTSCREEN), both exist here and are equal.
    """

    UNKNOWN = pygame.K_UNKNOWN

    # Control and whitespace
    BACKSPACE = pygame.K_BACKSPACE
    TAB = pygame.K_TAB
    RETURN = pygame.K_RETURN
    ESCAPE = pygame.K_ESCAPE
    SPACE = pygame.K_SPACE
    DELETE = pygame.K_DELETE

    # Punctuation and symbols
    EXCLAIM = pygame.K_EXCLAIM
    QUOTEDBL = pygame.K_QUOTEDBL
    HASH = pygame.K_HASH
    DOLLAR = pygame.K_DOLLAR
    PERCENT = pygame.K_PERCENT
    AMPERSAND = pygame.K_AMPERSAND
    QUOTE = pygame.K_QUOTE
    LEFTPAREN = pygame.K_LEFTPAREN
    RIGHTPAREN = pygame.K_RIGHTPAREN
    ASTERISK = pygame.K_ASTERISK
    PLUS = pygame.K_PLUS
    COMMA = pygame.K_COMMA
    MINUS = pygame.K_MINUS
    PERIOD = pygame.K_PERIOD
    SLASH = pygame.K_SLASH
    COLON = pygame.K_COLON
    SEMICOLON = pygame.K_SEMICOLON
    LESS = pygame.K_LESS
    EQUALS = pygame.K_EQUALS
    GREATER = pygame.K_GREATER
    QUESTION = pygame.K_QUESTION
    AT = pygame.K_AT
    LEFTBRACKET = pygame.K_LEFTBRACKET
    BACKSLASH = pygame.K_BACKSLASH
    RIGHTBRACKET = pygame.K_RIGHTBRACKET
    CARET = pygame.K_CARET
    UNDERSCORE = pygame.K_UNDERSCORE
    BACKQUOTE = pygame.K_BACKQUOTE

    # Number row
    DIGIT_0 = pygame.K_0
    DIGIT_1 = pygame.K_1
    DIGIT_2 = pygame.K_2
    DIGIT_3 = pygame.K_3
    DIGIT_4 = pygame.K_4
    DIGIT_5 = pygame.K_5
    DIGIT_6 = pygame.K_6
    DIGIT_7 = pygame.K_7
    DIGIT_8 = pygame.K_8
    DIGIT_9 = pygame.K_9

    # Letters
    A = pygame.K_a
    B = pygame.K_b
    C = pygame.K_c
    D = pygame.K_d
    E = pygame.K_e
    F = pygame.K_f
    G = pygame.K_g
    H = pygame.K_h
    I = pygame.K_i
    J = pygame.K_j
    K = pygame.K_k
    L = pygame.K_l
    M = pygame.K_m
    N = pygame.K_n
    O = pygame.K_o
    P = pygame.K_p
    Q = pygame.K_q
    R = pygame.K_r
    S = pygame.K_s
    T = pygame.K_t
    U = pygame.K_u
    V = pygame.K_v
    W = pygame.K_w
    X = pygame.K_x
    Y = pygame.K_y
    Z = pygame.K_z

    # Function keys
    F1 = pygame.K_F1
    F2 = pygame.K_F2
    F3 = pygame.K_F3
    F4 = pygame.K_F4
    F5 = pygame.K_F5
    F6 = pygame.K_F6
    F7 = pygame.K_F7
    F8 = pygame.K_F8
    F9 = pygame.K_F9
    F10 = pygame.K_F10
    F11 = pygame.K_F11
    F12 = pygame.K_F12
    F13 = pygame.K_F13
    F14 = pygame.K_F14
    F15 = pygame.K_F15

    # Navigation and editing
    INSERT = pygame.K_INSERT
    HOME = pygame.K_HOME
    END = pygame.K_END
    PAGEUP = pygame.K_PAGEUP
    PAGEDOWN = pygame.K_PAGEDOWN
    UP = pygame.K_UP
    DOWN = pygame.K_DOWN
    LEFT = pygame.K_LEFT
    RIGHT = pygame.K_RIGHT

    # Locks
    CAPSLOCK = pygame.K_CAPSLOCK
    NUMLOCK = pygame.K_NUMLOCK
    NUMLOCKCLEAR = pygame.K_NUMLOCKCLEAR
    SCROLLLOCK = pygame.K_SCROLLLOCK
    SCROLLOCK = pygame.K_SCROLLOCK

    # Keypad
    KP_0 = pygame.K_KP_0
    KP_1 = pygame.K_KP_1
    KP_2 = pygame.K_KP_2
    KP_3 = pygame.K_KP_3
    KP_4 = pygame.K_KP_4
    KP_5 = pygame.K_KP_5
    KP_6 = pygame.K_KP_6
    KP_7 = pygame.K_KP_7
    KP_8 = pygame.K_KP_8
    KP_9 = pygame.K_KP_9
    KP0 = pygame.K_KP0
    KP1 = pygame.K_KP1
    KP2 = pygame.K_KP2
    KP3 = pygame.K_KP3
    KP4 = pygame.K_KP4
    KP5 = pygame.K_KP5
    KP6 = pygame.K_KP6
    KP7 = pygame.K_KP7
    KP8 = pygame.K_KP8
    KP9 = pygame.K_KP9
    KP_PERIOD = pygame.K_KP_PERIOD
    KP_DIVIDE = pygame.K_KP_DIVIDE
    KP_MULTIPLY = pygame.K_KP_MULTIPLY
    KP_MINUS = pygame.K_KP_MINUS
    KP_PLUS = pygame.K_KP_PLUS
    KP_ENTER = pygame.K_KP_ENTER
    KP_EQUALS = pygame.K_KP_EQUALS

    # Modifiers
    LSHIFT = pygame.K_LSHIFT
    RSHIFT = pygame.K_RSHIFT
    LCTRL = pygame.K_LCTRL
    RCTRL = pygame.K_RCTRL
    LALT = pygame.K_LALT
    RALT = pygame.K_RALT
    LGUI = pygame.K_LGUI
    LMETA = pygame.K_LMETA
    LSUPER = pygame.K_LSUPER
    RGUI = pygame.K_RGUI
    RMETA = pygame.K_RMETA
    RSUPER = pygame.K_RSUPER
    MODE = pygame.K_MODE

    # System and other
    PRINT = pygame.K_PRINT
    PRINTSCREEN = pygame.K_PRINTSCREEN
    PAUSE = pygame.K_PAUSE
    BREAK = pygame.K_BREAK
    SYSREQ = pygame.K_SYSREQ
    CLEAR = pygame.K_CLEAR
    HELP = pygame.K_HELP
    MENU = pygame.K_MENU
    POWER = pygame.K_POWER
    EURO = pygame.K_EURO
    CURRENCYUNIT = pygame.K_CURRENCYUNIT
    CURRENCYSUBUNIT = pygame.K_CURRENCYSUBUNIT
    AC_BACK = pygame.K_AC_BACK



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
