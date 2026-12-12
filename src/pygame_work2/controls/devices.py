from pygame import mouse
from pygame.constants import KMOD_SHIFT

from ..logic.constants import InputState, MouseButton, KeyboardKey
from ..mathematics.shapes import Point
from .binders import ButtonFuncBinder
from .buttons import Button, Key

__all__ = ["InputDevice",
           "Mouse",
           "Keyboard"]


class InputDevice:
    def __init__(self, buttons):
        self.buttons = buttons
        self._binds = {state: ButtonFuncBinder() for state in InputState}

    def get_press_down_buttons(self):
        return list(button for button in self.buttons.values() if button.get_press_down())

    def get_press_up_buttons(self):
        return list(button for button in self.buttons.values() if button.get_press_up())

    def get_pressed_buttons(self):
        return list(button for button in self.buttons.values() if button.get_pressed())

    def check_buttons_press_down(self, *button_indices):
        return all(self.buttons[index].get_press_down() for index in button_indices)

    def check_buttons_press_up(self, *button_indices):
        return all(self.buttons[index].get_press_up() for index in button_indices)

    def check_buttons_pressed(self, *button_indices):
        return all(self.buttons[index].get_pressed() for index in button_indices)

    def reset_buttons(self):
        for button in self.buttons.values(): button.reset()

    def update_buttons(self):
        for button in self.buttons.values(): button.update()
        self.update_binds_pressed(*self.get_pressed_buttons())

    def update(self): self.update_buttons()

    def append_binds(self, binds_index, func, *button_types):
        self._binds[binds_index].append(func, *button_types)

    def remove_binds(self, binds_index, func, *button_types):
        self._binds[binds_index].remove(func, *button_types)

    def clear_binds(self, binds_index, *button_types):
        self._binds[binds_index].clear(*button_types)

    def new(self, binds_index, *button_types):
        def wrapper(func):
            self.append_binds(binds_index, func, *button_types)
            return func
        return wrapper

    def update_binds(self, binds_index, *active_events):
        self._binds[binds_index].update(*active_events)

    def append_binds_down(self, func, *button_types): self.append_binds(InputState.DOWN, func, *button_types)

    def append_binds_up(self, func, *button_types): self.append_binds(InputState.UP, func, *button_types)

    def append_binds_pressed(self, func, *button_types): self.append_binds(InputState.PRESSED, func, *button_types)

    def remove_binds_down(self, func, *button_types): self.remove_binds(InputState.DOWN, func, *button_types)

    def remove_binds_up(self, func, *button_types): self.remove_binds(InputState.UP, func, *button_types)

    def remove_binds_pressed(self, func, *button_types): self.remove_binds(InputState.PRESSED, func, *button_types)

    def clear_binds_down(self, *button_types): self.clear_binds(InputState.DOWN, *button_types)

    def clear_binds_up(self, *button_types): self.clear_binds(InputState.UP, *button_types)

    def clear_binds_pressed(self, *button_types): self.clear_binds(InputState.PRESSED, *button_types)

    def new_down(self, *button_types): return self.new(InputState.DOWN, *button_types)
    
    def new_up(self, *button_types): return self.new(InputState.UP, *button_types)
    
    def new_pressed(self, *button_types): return self.new(InputState.PRESSED, *button_types)

    def update_binds_down(self, *active_events): self.update_binds(InputState.DOWN, *active_events)

    def update_binds_up(self, *active_events): self.update_binds(InputState.UP, *active_events)

    def update_binds_pressed(self, *active_events): self.update_binds(InputState.PRESSED, *active_events)


class Mouse(InputDevice, Point):
    def __init__(self, x, y):
        InputDevice.__init__(self, {index: Button(index) for index in MouseButton})
        Point.__init__(self, x, y)

        self.left = self.buttons[MouseButton.LEFT]
        self.right = self.buttons[MouseButton.RIGHT]
        self.middle = self.buttons[MouseButton.MIDDLE]

        self.moving = False
        self.visible = True

        self.dx = 0
        self.dy = 0

    def update_button_down(self, event):
        button = self.buttons.get(event.button)
        if button is None:
            print(f"Warning: event {event} has no corresponding button ")
            return
        button.set_press_down()
        self.update_binds_down(*self.get_press_down_buttons())

    def update_button_up(self, event):
        button = self.buttons.get(event.button)
        if button is None:
            print(f"Warning: button {event} has no corresponding button ")
            return
        button.set_press_up()
        self.update_binds_up(*self.get_press_up_buttons())

    def update(self):
        self.update_buttons()
        self.update_pos()

    def set_x(self, x):
        Point.set_x(self, x)
        mouse.set_pos(self.x, self.y)

    def set_y(self, y):
        Point.set_y(self, y)
        mouse.set_pos(self.x, self.y)

    def set_pos(self, x, y):
        Point.set_pos(self, x, y)
        mouse.set_pos(self.x, self.y)

    def set_visible(self, visible):
        self.visible = visible
        mouse.set_visible(visible)

    def update_pos(self):
        mouse_x, mouse_y = mouse.get_pos()
        self.moving = mouse_x != self.x or mouse_y != self.y

        if self.moving:
            self.dx = mouse_x - self.x
            self.dy = mouse_y - self.y
            self.x = mouse_x
            self.y = mouse_y
        else:
            self.dx = 0
            self.dy = 0



class Keyboard(InputDevice):
    def __init__(self):
        InputDevice.__init__(self, {index: Key(index) for index in KeyboardKey})
        self.last_button = None
        self.writing_mode = True

    def update_button_down(self, event):
        button = self.buttons.get(event.key)
        if button is None:
            print(f"Warning: event {event} has no corresponding button ")
            return
        button.set_press_down()
        button.set_properties(event.mod, event.unicode)
        self.last_button = button
        self.update_binds_down(*self.get_press_down_buttons())

    def update_button_up(self, event):
        button = self.buttons.get(event.key)
        if button is None:
            print(f"Warning: button {event} has no corresponding button ")
            return
        button.set_press_up()
        if button is self.last_button:
            self.last_button = None
        if self.writing_mode and button.type in (KeyboardKey.LSHIFT, KeyboardKey.RSHIFT):
            self.reset_shift()
        self.update_binds_up(*self.get_press_up_buttons())

    def reset_shift(self):
        for button in self.get_pressed_buttons():
            if button.get_mod() & KMOD_SHIFT:
                button.set_press_up()
                if button is self.last_button:
                    self.last_button = None
