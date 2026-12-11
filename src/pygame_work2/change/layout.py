"""Layouts that position (and for LayoutFill, size) a shape within an area such as the window or a group.

Each layout handles one axis: a shape has one layout for x (x_mode) and one for y (y_mode).
"""
from pygame_work2.logic.constants import Align, Axis

__all__ = [
    "Default",
    "Anchor",
    "Left",
    "Right",
    "Top",
    "Bottom",
    "MiddleX",
    "MiddleY",
    "Fraction",
    "Fill",
]


class Default:
    """No layout: the shape keeps the position and size it was given."""
    def __init__(self, shape, axis):
        self.shape = shape
        self.axis = axis

    def align_x(self, total, start=0):
        """Position the shape along the x-axis of an area that starts at `start` and is `total` wide."""

    def align_y(self, total, start=0):
        """Position the shape along the y-axis of an area that starts at `start` and is `total` high."""

    def align(self, total_x, total_y, start_x=0, start_y=0):
        if self.axis == Axis.X: self.align_x(total_x, start_x)
        if self.axis == Axis.Y: self.align_y(total_y, start_y)

    def update_alignment_x(self, d_width):
        """Keep the shape aligned after its width changed by `d_width`."""

    def update_alignment_y(self, d_height):
        """Keep the shape aligned after its height changed by `d_height`."""

    def update_alignment(self, d_width, d_height):
        if self.axis == Axis.X: self.update_alignment_x(d_width)
        if self.axis == Axis.Y: self.update_alignment_y(d_height)

    def align_from_rect_x(self, rect):
        self.align_x(rect.width, rect.x)

    def align_from_rect_y(self, rect):
        self.align_y(rect.height, rect.y)

    def align_from_rect(self, rect):
        if self.axis == Axis.X: self.align_from_rect_x(rect)
        if self.axis == Axis.Y: self.align_from_rect_y(rect)

    @staticmethod
    def from_variable(obj, shape, axis):
        """Return obj if it is a layout already, otherwise the layout for an Align value (or the same plain int)."""
        if isinstance(obj, Default):
            return obj
        return FROM_ALIGN[obj](shape, axis)


class Anchor(Default):
    """Line up the point `anchor` of the way along the shape with the point `fraction` of the way along the area.

    An anchor of 0 is the shape's left/top edge, 0.5 its middle and 1 its right/bottom edge; when no anchor is
    given it equals the fraction. The offset is added to the resulting position.
    """

    def __init__(self, shape, axis, offset=0, fraction=0.0, anchor=None):
        Default.__init__(self, shape, axis)
        self.offset = offset
        self.fraction = fraction
        self.anchor = fraction if anchor is None else anchor

    def align_x(self, total, start=0):
        self.shape.set_x(start + self.fraction * total - self.anchor * self.shape.width + self.offset)

    def align_y(self, total, start=0):
        self.shape.set_y(start + self.fraction * total - self.anchor * self.shape.height + self.offset)

    def update_alignment_x(self, d_width):
        if self.anchor: self.shape.move_x(-self.anchor * d_width)

    def update_alignment_y(self, d_height):
        if self.anchor: self.shape.move_y(-self.anchor * d_height)

    def set_offset_x(self, offset):
        self.shape.move_x(offset - self.offset)
        self.offset = offset

    def set_offset_y(self, offset):
        self.shape.move_y(offset - self.offset)
        self.offset = offset


class Left(Anchor):
    def __init__(self, shape, offset=0):
        Anchor.__init__(self, shape, Axis.X, offset, 0)


class Right(Anchor):
    def __init__(self, shape, offset=0):
        Anchor.__init__(self, shape, Axis.X, offset, 1)


class Top(Anchor):
    def __init__(self, shape, offset=0):
        Anchor.__init__(self, shape, Axis.Y, offset, 0)


class Bottom(Anchor):
    def __init__(self, shape, offset=0):
        Anchor.__init__(self, shape, Axis.Y, offset, 1)


# TODO fix that one layoutmiddle also works,
# TODO should these be separate classes?
class MiddleX(Anchor):
    def __init__(self, shape, offset=0):
        Anchor.__init__(self, shape, Axis.X, offset, 0.5)


class MiddleY(Anchor):
    def __init__(self, shape, offset=0):
        Anchor.__init__(self, shape, Axis.Y, offset, 0.5)


class Fraction(Anchor):
    """Centre the shape on the point a fraction of the way along the area, such as (1, 4) for a quarter."""

    def __init__(self, shape, axis, offset, fraction):
        self.numerator, self.denominator = fraction
        Anchor.__init__(self, shape, axis, offset, self.numerator / self.denominator, anchor=0.5)


# TODO fix this class
class Fill(Default):
    """Stretch the shape across the area: its left/top edge at offset_1, its right/bottom edge at offset_2."""

    def __init__(self, offset_1=0, offset_2=0):
        self.offset_1 = offset_1
        self.offset_2 = offset_2

    def align_x(self, total, start=0):
        self.shape.set_x(start + self.offset_1)
        self.shape.set_width(total - self.offset_1 + self.offset_2)

    def align_y(self, total, start=0):
        self.shape.set_y(start + self.offset_1)
        self.shape.set_height(total - self.offset_1 + self.offset_2)

    def set_offset_1_x(self, offset):
        """Move the left edge; the right edge stays in place."""
        d = offset - self.offset_1
        self.offset_1 = offset
        self.shape.move_x(d)
        self.shape.move_width(-d)

    def set_offset_1_y(self, offset):
        """Move the top edge; the bottom edge stays in place."""
        d = offset - self.offset_1
        self.offset_1 = offset
        self.shape.move_y(d)
        self.shape.move_height(-d)

    def set_offset_2_x(self, offset):
        """Move the right edge; the left edge stays in place."""
        d = offset - self.offset_2
        self.offset_2 = offset
        self.shape.move_width(d)

    def set_offset_2_y(self, offset):
        """Move the bottom edge; the top edge stays in place."""
        d = offset - self.offset_2
        self.offset_2 = offset
        self.shape.move_height(d)


FROM_ALIGN = {
    Align.DEFAULT: Default,
    Align.LEFT: Left,
    Align.RIGHT: Right,
    Align.TOP: Top,
    Align.BOTTOM: Bottom,
    Align.MIDDLE_X: MiddleX,
    Align.MIDDLE_Y: MiddleY,
    Align.FILL: Fill,
}
