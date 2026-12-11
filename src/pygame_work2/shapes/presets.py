from pygame import Color
from .basic import Text
from .collection import SurfaceGroup
from .interactables import Slider, CheckBox
from .button import RectButton
from ..logic.constants import Default
# from ..logic.layout import LayoutMiddleX

__all__ = ["default_slider", "default_check_box", "default_button"]


def default_slider(x, y, color, font, header_text, val_range, default_value,
                   rounding, value_change_function=None):
    """Create default slider using preset.

    :param x: x-coordinate
    :type x: float
    :param y: y-coordinate
    :type y: float
    :param color: base RGB color of all shapes in Slider
    :type color: _Color
    :param font: text font of header and value
    :type font: str
    :param header_text: text list of header-text
    :type header_text: list or set or tuple
    :param val_range: number range between which sliver-value is defined
    :type val_range: (float, float)
    :param default_value: default sliver-value
    :type default_value: float
    :param rounding: to which decimal point the sliver-value is rounded (0 is int)
    :type rounding: int
    :param value_change_function: object to store function and needed parameters, called when value is changed
    :type value_change_function: _FunctionLoader
    :return:
    :rtype: _Slider
    """
    header_color = color - Color(30, 30, 30, 0)
    slider_color = color + Color(30, 30, 30, 0)
    value_color = color

    return Slider(x, y, 270, 90, 200, 50, header_color, font, 30, header_text, slider_color,
                  Color(30, 30, 30), Color(250, 250, 250), value_color, font, 30, ["-"], val_range, default_value,
                  rounding, value_change_function)


def default_check_box(x, y, color, box_text, value1, value2, value_change_function=None):
    """Create default checkbox using preset.

    :param x: x-coordinate
    :type x: float
    :param y: y-coordinate
    :type y: float
    :param color: RGB color of the box
    :type color: _Color
    :param box_text: default text to display
    :type box_text: str
    :param value1: primary and default checkbox-value
    :type value1: object
    :param value2: secondary checkbox-value
    :type value2: object
    :param value_change_function: object to store function and needed parameters, called when value is changed
    :type value_change_function: _FunctionLoader
    :return:
    :rtype: _Checkbox
    """
    box_color = color
    line_color = color - Color(30, 30, 30, 0)
    value_color = Default.shape_color1

    return CheckBox(x, y, 50, 50, box_color, value_color, line_color, 5, Default.font, Default.pt,
                    (box_text,), value1, value2, value_change_function)


def default_button(x, y, color, box_text, press_up_function, press_down_function=None,
                   pressed_function=None, hover_function=None, width=150, height=50):
    """Create default rectangular button using preset.

    :param x: x-coordinate
    :type x: float
    :param y: y-coordinate
    :type y: float
    :param color: RGB color
    :type color: _Color or (int, int, int)
    :param box_text: content of centre text of button
    :type box_text: str
    :param press_up_function: object to store function and needed parameters, called when button is pressed up
    :type press_up_function: FunctionLoader or _Sequence or function or None
    :param press_down_function: object to store function and needed parameters, called when button is pressed down
    :type press_down_function: FunctionLoader or _Sequence or function or None
    :param pressed_function: object to store function and needed parameters, called when button is pressed
    :type pressed_function: FunctionLoader or _Sequence or function or None
    :param hover_function: object to store function and needed parameters, called when button is hovered over
    :type hover_function: FunctionLoader or _Sequence or function or None
    :return:
    :rtype: _Group
    """
    button = RectButton(0, 0, width, height, color, press_up_function, press_down_function, pressed_function,
                        hover_function)
    text = Text(0, 0, 35, Default.font, [[box_text]])
    # LayoutMiddleX(text).align_from_rect_x(button)
    # LayoutMiddleX(text).align_from_rect_y(button)

    return SurfaceGroup(x, y, [button, text], 200, 100)
