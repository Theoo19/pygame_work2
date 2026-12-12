from ..logic.timing import Timer
from ..logic.constants import InputState
from .binders import ButtonFuncBinder

__all__ = ["Button",
           "InputDevice"]


class Button:
    def __init__(self, index):
        self.type = index
        self._pressed = False
        self._press_down = False
        self._press_up = False
        self._timer = Timer()
        self._last_pressed_time = 0

    def get_type(self): return self.type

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


class InputDevice:
    def __init__(self):
        self._binds = {state: ButtonFuncBinder() for state in InputState}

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

    def new_down(self, *button_types): return self.new(InputState.DOWN, *button_types)
    
    def new_up(self, *button_types): return self.new(InputState.UP, *button_types)
    
    def new_pressed(self, *button_types): return self.new(InputState.PRESSED, *button_types)

    def update_binds_down(self, *active_events): self.update_binds(InputState.DOWN, *active_events)

    def update_binds_up(self, *active_events): self.update_binds(InputState.UP, *active_events)

    def update_binds_pressed(self, *active_events): self.update_binds(InputState.PRESSED, *active_events)
