from pygame import K_LSHIFT, K_RSHIFT

from ..logic.constants import CharacterType
from .device import Button

__all__ = ["Key",
           "Keyboard"]


class Key(Button):
    def __init__(self, index, mod=0, unicode=""):
        Button.__init__(self, index)
        self._mod = mod
        self._unicode = unicode

    def is_char(self): return self._unicode != "" and self._unicode.isprintable()

    def is_char_type(self, char_type): return self._unicode != "" and self._unicode in char_type

    def get_mod(self): return self._mod

    def get_unicode(self): return self._unicode

    def get_char(self):
        if self.is_char(): return self._unicode
        return None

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


class KeyboardObject:
    def __init__(self):
        self.last_key = None
        self.active_keys = list()
        self.writing_mode = True

        self.__key_binds_down = list()
        self.__key_binds_up = list()
        self.__key_binds_pressed = list()

    @staticmethod
    def _add_binds(key_list, func, keys):
        keys = set(sorted(list(keys)))
        for key_bind in key_list:
            if key_bind[0] == keys:
                key_list.remove(key_bind)
                break
        key_list.append((keys, func))

    def _active_keys_types(self):
        return list(key.get_type() for key in self.active_keys)

    def update_key_down(self, event):
        self.last_key = Key(event.key, event.mod, event.unicode)
        self.last_key.set_press_down()
        self.active_keys.append(self.last_key)

        active_keys = set(key.get_type() for key in self.active_keys)
        for combination in self.__key_binds_down:
            keys, func = combination
            if keys.issubset(active_keys):
                func()

    def update_key_up(self, event):
        for key in self.active_keys:
            if key.get_type() == event.key:
                key.set_press_up()
                if self.writing_mode and key.get_type() in (K_LSHIFT, K_RSHIFT):
                    self.reset_shift()

        active_keys = set(key.get_type() for key in self.active_keys)
        for combination in self.__key_binds_up:
            keys, func = combination
            if keys.issubset(active_keys):
                func()

    def reset_shift(self):
        for key in self.active_keys:
            if key.get_mod() == 1 or key.get_mod() == 2:
                key.set_press_up()

    def reset_last_keys(self):
        for key in self.active_keys:
            if not key.get_pressed():
                self.active_keys.remove(key)
                if key == self.last_key:
                    self.last_key = None

    def update_keys(self):
        for key in self.active_keys:
            key.update()

        active_keys = set(key.get_type() for key in self.active_keys)
        for combination in self.__key_binds_pressed:
            keys, func = combination
            if keys.issubset(active_keys):
                func()

    def update(self):
        self.reset_last_keys()
        self.update_keys()
        if len(self.active_keys) > 0:
            print(self.active_keys)

    def set_key_bind_down(self, func, *keys):
        Keyboard._add_binds(self.__key_binds_down, func, keys)

    def set_key_bind_up(self, func, *keys):
        Keyboard._add_binds(self.__key_binds_up, func, keys)

    def set_key_bind_pressed(self, func, *keys):
        Keyboard._add_binds(self.__key_binds_pressed, func, keys)

    def get_key_pressed(self, *keys):
        return all(key in self._active_keys_types() for key in keys)

    def get_key_down(self, keypress):
        for key in self.active_keys:
            if keypress == key.get_type() and key.get_press_down():
                return True
        return False

    def get_key_up(self, keypress):
        for key in self.active_keys:
            if keypress == key.get_type() and key.get_press_up():
                return True
        return False

    def get_key(self, keypress):
        for key in self.active_keys:
            if key.get_type() == keypress:
                return key
        return None

    def key_bind_down(self, *keys):
        def wrapper(func):
            self.set_key_bind_down(func, *keys)
            return func
        return wrapper

    def key_bind_up(self, *keys):
        def wrapper(func):
            self.set_key_bind_up(func, *keys)
            return func
        return wrapper

    def key_bind_pressed(self, *keys):
        def wrapper(func):
            self.set_key_bind_pressed(func, *keys)
            return func
        return wrapper


Keyboard = KeyboardObject()
