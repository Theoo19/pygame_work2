from pygame import mouse
from ..mathematics import collision
from ..mathematics.shapes import Point
from ..logic.constants import MouseButton
from .device import Button, InputDevice

__all__ = ["MouseObject",
           "Mouse"]


class MouseObject(InputDevice, Point):
    def __init__(self, x, y):
        InputDevice.__init__(self)
        Point.__init__(self, x, y)

        self.buttons = {index: Button(index) for index in MouseButton}

        self.left = self.buttons[MouseButton.LEFT]
        self.right = self.buttons[MouseButton.RIGHT]
        self.middle = self.buttons[MouseButton.MIDDLE]

        self.moving = False
        self.visible = True

        self.dx = 0
        self.dy = 0

    def get_press_down_buttons(self):
        return list(button for button in self.buttons.values() if button.get_press_down())

    def get_press_up_buttons(self):
        return list(button for button in self.buttons.values() if button.get_press_up())

    def get_pressed_buttons(self):
        return list(button for button in self.buttons.values() if button.get_pressed())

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
        if mouse_x != self.x or mouse_y != self.y:
            self.moving = True
            self.dx = mouse_x - self.x
            self.dy = mouse_y - self.y
            self.x = mouse_x
            self.y = mouse_y
        else:
            self.moving = False
            self.dx = 0
            self.dy = 0

    def in_rect(self, rect):
        return collision.rect_point(rect, self)

    def in_circle(self, circle):
        return collision.circle_point(circle, self)

    def in_polygon(self, polygon):
        return collision.polygon_point(polygon, self)

    def reset_buttons(self):
        for button in self.buttons.values(): button.reset()

    def update_buttons(self):
        for button in self.buttons.values(): button.update()
        self.update_binds_pressed(*self.get_pressed_buttons())

    def update_button_up(self, event):
        button = self.buttons.get(event.button)
        if button is None: return
        button.set_press_up()
        self.update_binds_up(*self.get_press_up_buttons())

    def update_button_down(self, event):
        button = self.buttons.get(event.button)
        if button is None: return
        button.set_press_down()
        self.update_binds_down(*self.get_press_down_buttons())

    def update(self):
        self.update_pos()
        self.update_buttons()


Mouse = MouseObject(0, 0)
