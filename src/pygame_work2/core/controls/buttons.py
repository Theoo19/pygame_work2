from ...common.constants import CharacterType
from ...motion.timing import Timer

__all__ = ["Button",
           "Key"]


class Button:
    def __init__(self, index):
        self.type = index

        self._pressed = False
        self._press_down = False
        self._press_up = False
        self._timer = Timer()
        self._last_pressed_time = 0

    def get_pressed(self): return self._pressed

    def get_press_down(self): return self._press_down

    def get_press_up(self): return self._press_up

    def get_pressed_time(self): return self._timer.get_counter()

    def get_timer(self): return self._timer

    def get_last_time(self): return self._last_pressed_time

    def get_timed_pressed_interval(self, ticks, threshold=1/2, interval=1/15):
        counter = self._timer.get_counter()
        step = max(1, round(ticks * interval))
        return counter > ticks * threshold and counter % step == 0

    def set_press_down(self):
        self._press_down = True
        self._pressed = True
        self._timer.start()

    def set_press_up(self):
        self._press_up = True
        self._pressed = False
        self._last_pressed_time = self._timer.get_counter()
        self._timer.reset()

    def reset(self):
        self._press_down = False
        self._press_up = False

    def update(self):
        self.reset()
        self._timer.tick()


class Key(Button):
    def __init__(self, index, mod=0, unicode=""):
        Button.__init__(self, index)
        self._mod = mod
        self._unicode = unicode

    def set_properties(self, mod=0, unicode=""):
        self._mod = mod
        self._unicode = unicode

    def reset_properties(self):
        self._mod = 0
        self._unicode = ""

    def set_press_up(self):
        Button.set_press_up(self)
        self.reset_properties()

    def is_char(self): return self._unicode != "" and self._unicode.isprintable()

    def is_char_type(self, char_type): return self._unicode != "" and self._unicode in char_type

    def get_mod(self): return self._mod

    def get_unicode(self): return self._unicode

    def get_char(self): return self._unicode if self.is_char() else None

    def set_mod(self, mod): self._mod = mod

    def set_unicode(self, unicode): self._unicode = unicode

    def is_alpha(self): return self._unicode.isalpha()

    def is_numeric(self): return self._unicode.isnumeric()

    def is_lower(self): return self._unicode.islower()

    def is_upper(self): return self._unicode.isupper()

    def check_character_type_validity(self, character_preset):
        match character_preset:
            case CharacterType.ALL:
                return self.is_char()
            case CharacterType.ALPHA:
                return self.is_alpha()
            case CharacterType.NUMERIC:
                return self.is_numeric()
            case _:
                return False
