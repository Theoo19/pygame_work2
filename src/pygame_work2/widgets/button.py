from pygame import Color

from ..common.constants import ButtonState, MouseButton
from ..shapes.basic import FilledRect, FilledCircle, FilledPolygon  # TODO port to the Style* classes
from ..shapes.collection import SurfaceGroup
from ..shapes.surface import SurfaceRect
# TODO FunctionLoader no longer exists, but AbstractButton still uses it

__all__ = [
    "AbstractButton",
    "SurfaceButton",
    "RectButton",
    "CircleButton",
    "PolygonButton",
    "GroupButton",
]


class AbstractButton:
    """A class to contain the abstract functionality of a button without a visual implementation."""

    def __init__(self, press_up_function, press_down_function, pressed_function, hover_function):
        """Initiate AbstractButton object.

        :param press_up_function: object to store function and needed parameters, called when button is pressed up
        :type press_up_function: _FunctionLoader or _Sequence or function or None
        :param press_down_function: object to store function and needed parameters, called when button is pressed down
        :type press_down_function: _FunctionLoader or _Sequence or function or None
        :param pressed_function: object to store function and needed parameters, called when button is pressed
        :type pressed_function: _FunctionLoader or _Sequence or function or None
        :param hover_function: object to store function and needed parameters, called when button is hovered over
        :type hover_function: _FunctionLoader or _Sequence or function or None
        """
        self.press_up_function = FunctionLoader.from_variable(press_up_function)
        self.press_down_function = FunctionLoader.from_variable(press_down_function)
        self.pressed_function = FunctionLoader.from_variable(pressed_function)
        self.hover_function = FunctionLoader.from_variable(hover_function)
        self.mouse_hover = False
        self.mouse_click = False
        self.state_change = ButtonState.DEFAULT

    def _update_state(self):
        """Update the visual representation of the button state using the state_change attribute.

        Template to be inherited and modified for visual button classes. If there is a state_change, it should have
        some visual representation.
        """
        pass

    def collide_point(self, mouse_object):
        """Check if a point is within the defined area of the button.

        Template to be inherited and modified for visual button classes. If there is a collide, it should return True.

        :type mouse_object: _MouseObject
        :rtype: bool
        """
        return False

    def mouse_states(self, mouse_object, mouse_button_type=MouseButton.LEFT):
        """Update the state_change attribute according to the point position and the mouse button states.

        Detect any changes in the state of the button. There is a state change if:
        -The point went from outside the defined area into the defined area of the button (hover)
        -The point went from inside the defined area outside the defined area of the button (default)
        -The left mouse button clicked down while inside the defined area of the button (click)
        -The left mouse button clicked up while inside the defined area of the button (hover)

        Attribute "state_change" will be updated following the state change (default / hover / click), with no state
        change it will be reset (none). Two bool values keep track of the relation between the button and the mouse:
        mouse_hover and mouse_click.

        When state change "hover -> click" occurs, press_down_function is executed.
        When state change "click -> hover" occurs, press_up_function is executed.
        When the point is inside the defined area of the button, pressed_function is executed.


        :param mouse_object: point used for the collide function
        :type mouse_object: _MouseObject
        :param mouse_button_type: specifies mouse button used: left (1), middle (2), right (3)
        :type mouse_button_type: int
        :return: if there is a state change
        :rtype: bool
        """

        mouse_button = mouse_object.buttons[mouse_button_type]
        self.state_change = ButtonState.NONE
        if self.collide_point(mouse_object):
            self.hover_function.execute()
            if not self.mouse_hover:
                self.mouse_hover = True
                self.state_change = ButtonState.HOVER
            if mouse_button.get_press_down():
                self.mouse_click = True
                self.state_change = ButtonState.CLICK
                self.press_down_function.execute()
            elif self.mouse_click:
                if mouse_button .get_press_up():
                    self.mouse_click = False
                    self.state_change = ButtonState.HOVER
                    self.press_up_function.execute()
                else:
                    self.pressed_function.execute()
        elif self.mouse_hover:
            self.mouse_hover = False
            self.mouse_click = False
            self.state_change = ButtonState.DEFAULT
        self._update_state()
        return self.state_change != ButtonState.NONE

    def tick(self, application):
        """Code behavior of the shapes during the loop of the application."""
        return self.mouse_states(application.mouse)


class SurfaceButton(AbstractButton, SurfaceRect):
    """A class to represent a rectangular button with a two-dimensional color-array in two-dimensional space."""

    def __init__(self, x, y, width, height, state_surfaces, press_up_function, press_down_function,
                 pressed_function, hover_function):
        """Initiate SurfaceButton object, inheriting from AbstractButton and SurfaceRect class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        :param state_surfaces: surface to display depending on the state of the button (default / hover / click)
        :type state_surfaces: [_Surface, _Surface, _Surface]
        :type press_up_function: _FunctionLoader or _Sequence or function or None
        :type press_down_function: _FunctionLoader or _Sequence or function or None
        :type pressed_function: _FunctionLoader or _Sequence or function or None
        :type hover_function: _FunctionLoader or _Sequence or function or None
        """
        SurfaceRect.__init__(self, x, y, width, height)
        AbstractButton.__init__(self, press_up_function, press_down_function, pressed_function, hover_function)
        self.state_surfaces = state_surfaces
        self._update_state()

    def _update_state(self):
        """Update the visual representation (surface) of the button state using the state_change attribute."""
        if self.state_change != ButtonState.NONE:
            try:
                SurfaceRect.set_surface(self, self.state_surfaces[self.state_change])
            except IndexError:
                pass

    def collide_point(self, mouse_object):
        """Check if a point is within the defined area of the button.

        :type mouse_object: _MouseObject
        :rtype: bool
        """
        return SurfaceRect.collide_point(self, mouse_object)


class RectButton(AbstractButton, FilledRect):
    """A class to represent a rectangular button with color in two-dimensional space."""

    def __init__(self, x, y, width, height, color, press_up_function, press_down_function,
                 pressed_function, hover_function):
        """Initiate RectButton object, inheriting from AbstractButton and Rectangle class.

        :type x: float
        :type y: float
        :type width: float
        :type height: float
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type press_up_function: _FunctionLoader or _Sequence or function or None
        :type press_down_function: _FunctionLoader or _Sequence or function or None
        :type pressed_function: _FunctionLoader or _Sequence or function or None
        :type hover_function: _FunctionLoader or _Sequence or function or None
        """
        FilledRect.__init__(self, x, y, width, height, color)
        AbstractButton.__init__(self, press_up_function, press_down_function, pressed_function, hover_function)
        self.default_color = self.color
        self.hover_color = self.default_color + Color(40, 40, 40, 0)
        self.click_color = self.default_color - Color(30, 30, 30, 0)
        self._update_state()

    def _update_state(self):
        """Update the visual representation (color) of the button state using the state_change attribute."""
        if self.state_change == ButtonState.DEFAULT:
            self.color = self.default_color
        elif self.state_change == ButtonState.HOVER:
            self.color = self.hover_color
        elif self.state_change == ButtonState.CLICK:
            self.color = self.click_color

    def collide_point(self, mouse_object):
        """Check if a point is within the defined area of the button.

        :type mouse_object: _MouseObject
        :rtype: bool
        """
        return FilledRect.collide_point(self, mouse_object)

    def set_color(self, color, update_hover_click=True):
        """Set color to certain value and update hover- and click-color.

        :param color: RGB color
        :type color: _Color
        :param update_hover_click: determines of hover- and click-color should also be updated
        :type update_hover_click: bool
        """
        self.default_color = color
        if update_hover_click:
            self.hover_color = self.default_color + Color(40, 40, 40, 0)
            self.click_color = self.default_color - Color(30, 30, 30, 0)
        if self.mouse_click:
            self.color = self.click_color
        elif self.mouse_hover:
            self.color = self.hover_color
        else:
            self.color = self.default_color


class CircleButton(RectButton, FilledCircle):
    """A class to represent a circular button with color in two-dimensional space."""

    def __init__(self, x, y, radius, color, press_up_function, press_down_function, pressed_function,
                 hover_function):
        """Initiate RectButton object, inheriting from AbstractButton and Rectangle class.

        :type x: float
        :type y: float
        :type radius: float
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type press_up_function: _FunctionLoader or _Sequence or function or None
        :type press_down_function: _FunctionLoader or _Sequence or function or None
        :type pressed_function: _FunctionLoader or _Sequence or function or None
        :type hover_function: _FunctionLoader or _Sequence or function or None
        """
        FilledCircle.__init__(self, x, y, radius, color)
        RectButton.__init__(self, x, y, radius * 2, radius * 2, color, press_up_function,
                            press_down_function, pressed_function, hover_function)

    def draw(self, surface):
        """Draw Circle to a given surface.

        :type surface: _Surface
        """
        FilledCircle.draw(self, surface)

    def collide_point(self, mouse_object):
        """Check if a point is within the defined area of the button.

        :type mouse_object: _MouseObject
        :rtype: bool
        """
        return FilledCircle.collide_point(self, mouse_object)


class PolygonButton(FilledPolygon, RectButton):
    """A class to represent a polygon button with color in two-dimensional space."""

    def __init__(self, x, y, points, color, press_up_function, press_down_function, pressed_function,
                 hover_function):
        """Initiate PolygonButton object, inheriting from RectButton and Polygon class.

        :type x: float
        :type y: float
        :type points: list of Point or tuple of Point
        :param color: RGB color
        :type color: _Color or (int, int, int)
        :type press_up_function: _FunctionLoader or _Sequence or function or None
        :type press_down_function: _FunctionLoader or _Sequence or function or None
        :type pressed_function: _FunctionLoader or _Sequence or function or None
        :type hover_function: _FunctionLoader or _Sequence or function or None
        """

        RectButton.__init__(self, x, y, 0, 0, color, press_up_function,
                            press_down_function, pressed_function, hover_function)
        FilledPolygon.__init__(self, x, y, points, color)

    def draw(self, surface):
        """Draw Polygon to a given surface.

        :type surface: _Surface
        """
        FilledPolygon.draw(self, surface)

    def collide_point(self, mouse_object):
        """Check if a point is within the defined area of the button.

        :type mouse_object: _MouseObject
        :rtype: bool
        """
        return FilledPolygon.collide_point(self, mouse_object)


class GroupButton(AbstractButton, SurfaceGroup):
    """A class to represent a group button with shapes in two-dimensional space."""

    def __init__(self, x, y, shapes, width, height, press_up_function,
                 press_down_function, pressed_function, hover_function):
        """Initiate GroupButton object, inheriting from AbstractButton and Group class.

        :type x: float
        :type y: float
        :type shapes: list of _Rect
        :type width: float
        :type height: float
        :type press_up_function: _FunctionLoader or _Sequence or function or None
        :type press_down_function: _FunctionLoader or _Sequence or function or None
        :type pressed_function: _FunctionLoader or _Sequence or function or None
        :type hover_function: _FunctionLoader or _Sequence or function or None
        """
        SurfaceGroup.__init__(self, x, y, shapes, width, height)
        AbstractButton.__init__(self, press_up_function, press_down_function, pressed_function, hover_function)

    def collide_point(self, mouse_object):
        """Check if a point is within the defined area of the button.
        
        Here the first shapes in the shapes list is chosen to check the collide against. This is to give the ability
        to add shapes to the group that aren't clickable. If the collide of the base shapes doesn't satisfy, a general
        "Box" or other shapes with transparent color can be chosen as base_shape to function as collide detection.

        :type mouse_object: _MouseObject
        :rtype: bool
        """
        for shape in self.shapes:
            if shape.collide_point(mouse_object):
                return True
        return False
