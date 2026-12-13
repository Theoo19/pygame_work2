from pygame import constants, Color
from enum import Flag, IntEnum, auto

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


class MouseButton(IntEnum):
    """Mouse buttons, numbered like pygame's MOUSEBUTTONDOWN / MOUSEBUTTONUP event.button values."""

    LEFT = constants.BUTTON_LEFT
    MIDDLE = constants.BUTTON_MIDDLE
    RIGHT = constants.BUTTON_RIGHT

    SCROLL_UP = constants.BUTTON_WHEELUP
    SCROLL_DOWN = constants.BUTTON_WHEELDOWN

    X1 = constants.BUTTON_X1
    X2 = constants.BUTTON_X2


class KeyboardKey(IntEnum):
    """Keyboard keys, equal to pygame's K_* constants and the event.key values of KEYDOWN / KEYUP events.

    Names are pygame's without the K_ prefix, in upper case (K_a is A, K_F4 is F4).
    The number row keys K_0 to K_9 are DIGIT_0 to DIGIT_9, since a name cannot start with a digit.
    Where pygame has two names for one key (K_PRINT and K_PRINTSCREEN), both exist here and are equal.
    """

    UNKNOWN = constants.K_UNKNOWN

    # Control and whitespace
    BACKSPACE = constants.K_BACKSPACE
    TAB = constants.K_TAB
    RETURN = constants.K_RETURN
    ESCAPE = constants.K_ESCAPE
    SPACE = constants.K_SPACE
    DELETE = constants.K_DELETE

    # Punctuation and symbols
    EXCLAIM = constants.K_EXCLAIM
    QUOTEDBL = constants.K_QUOTEDBL
    HASH = constants.K_HASH
    DOLLAR = constants.K_DOLLAR
    PERCENT = constants.K_PERCENT
    AMPERSAND = constants.K_AMPERSAND
    QUOTE = constants.K_QUOTE
    LEFTPAREN = constants.K_LEFTPAREN
    RIGHTPAREN = constants.K_RIGHTPAREN
    ASTERISK = constants.K_ASTERISK
    PLUS = constants.K_PLUS
    COMMA = constants.K_COMMA
    MINUS = constants.K_MINUS
    PERIOD = constants.K_PERIOD
    SLASH = constants.K_SLASH
    COLON = constants.K_COLON
    SEMICOLON = constants.K_SEMICOLON
    LESS = constants.K_LESS
    EQUALS = constants.K_EQUALS
    GREATER = constants.K_GREATER
    QUESTION = constants.K_QUESTION
    AT = constants.K_AT
    LEFTBRACKET = constants.K_LEFTBRACKET
    BACKSLASH = constants.K_BACKSLASH
    RIGHTBRACKET = constants.K_RIGHTBRACKET
    CARET = constants.K_CARET
    UNDERSCORE = constants.K_UNDERSCORE
    BACKQUOTE = constants.K_BACKQUOTE

    # Number row
    DIGIT_0 = constants.K_0
    DIGIT_1 = constants.K_1
    DIGIT_2 = constants.K_2
    DIGIT_3 = constants.K_3
    DIGIT_4 = constants.K_4
    DIGIT_5 = constants.K_5
    DIGIT_6 = constants.K_6
    DIGIT_7 = constants.K_7
    DIGIT_8 = constants.K_8
    DIGIT_9 = constants.K_9

    # Letters
    A = constants.K_a
    B = constants.K_b
    C = constants.K_c
    D = constants.K_d
    E = constants.K_e
    F = constants.K_f
    G = constants.K_g
    H = constants.K_h
    I = constants.K_i
    J = constants.K_j
    K = constants.K_k
    L = constants.K_l
    M = constants.K_m
    N = constants.K_n
    O = constants.K_o
    P = constants.K_p
    Q = constants.K_q
    R = constants.K_r
    S = constants.K_s
    T = constants.K_t
    U = constants.K_u
    V = constants.K_v
    W = constants.K_w
    X = constants.K_x
    Y = constants.K_y
    Z = constants.K_z

    # Function keys
    F1 = constants.K_F1
    F2 = constants.K_F2
    F3 = constants.K_F3
    F4 = constants.K_F4
    F5 = constants.K_F5
    F6 = constants.K_F6
    F7 = constants.K_F7
    F8 = constants.K_F8
    F9 = constants.K_F9
    F10 = constants.K_F10
    F11 = constants.K_F11
    F12 = constants.K_F12
    F13 = constants.K_F13
    F14 = constants.K_F14
    F15 = constants.K_F15

    # Navigation and editing
    INSERT = constants.K_INSERT
    HOME = constants.K_HOME
    END = constants.K_END
    PAGEUP = constants.K_PAGEUP
    PAGEDOWN = constants.K_PAGEDOWN
    UP = constants.K_UP
    DOWN = constants.K_DOWN
    LEFT = constants.K_LEFT
    RIGHT = constants.K_RIGHT

    # Locks
    CAPSLOCK = constants.K_CAPSLOCK
    NUMLOCK = constants.K_NUMLOCK
    NUMLOCKCLEAR = constants.K_NUMLOCKCLEAR
    SCROLLLOCK = constants.K_SCROLLLOCK
    SCROLLOCK = constants.K_SCROLLOCK

    # Keypad
    KP_0 = constants.K_KP_0
    KP_1 = constants.K_KP_1
    KP_2 = constants.K_KP_2
    KP_3 = constants.K_KP_3
    KP_4 = constants.K_KP_4
    KP_5 = constants.K_KP_5
    KP_6 = constants.K_KP_6
    KP_7 = constants.K_KP_7
    KP_8 = constants.K_KP_8
    KP_9 = constants.K_KP_9
    KP0 = constants.K_KP0
    KP1 = constants.K_KP1
    KP2 = constants.K_KP2
    KP3 = constants.K_KP3
    KP4 = constants.K_KP4
    KP5 = constants.K_KP5
    KP6 = constants.K_KP6
    KP7 = constants.K_KP7
    KP8 = constants.K_KP8
    KP9 = constants.K_KP9
    KP_PERIOD = constants.K_KP_PERIOD
    KP_DIVIDE = constants.K_KP_DIVIDE
    KP_MULTIPLY = constants.K_KP_MULTIPLY
    KP_MINUS = constants.K_KP_MINUS
    KP_PLUS = constants.K_KP_PLUS
    KP_ENTER = constants.K_KP_ENTER
    KP_EQUALS = constants.K_KP_EQUALS

    # Modifiers
    LSHIFT = constants.K_LSHIFT
    RSHIFT = constants.K_RSHIFT
    LCTRL = constants.K_LCTRL
    RCTRL = constants.K_RCTRL
    LALT = constants.K_LALT
    RALT = constants.K_RALT
    LGUI = constants.K_LGUI
    LMETA = constants.K_LMETA
    LSUPER = constants.K_LSUPER
    RGUI = constants.K_RGUI
    RMETA = constants.K_RMETA
    RSUPER = constants.K_RSUPER
    MODE = constants.K_MODE

    # System and other
    PRINT = constants.K_PRINT
    PRINTSCREEN = constants.K_PRINTSCREEN
    PAUSE = constants.K_PAUSE
    BREAK = constants.K_BREAK
    SYSREQ = constants.K_SYSREQ
    CLEAR = constants.K_CLEAR
    HELP = constants.K_HELP
    MENU = constants.K_MENU
    POWER = constants.K_POWER
    EURO = constants.K_EURO
    CURRENCYUNIT = constants.K_CURRENCYUNIT
    CURRENCYSUBUNIT = constants.K_CURRENCYSUBUNIT
    AC_BACK = constants.K_AC_BACK


class InputState(IntEnum):
    DOWN = 0
    UP = 1
    PRESSED = 2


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


# TODO maybe put this into some default shape python file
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
