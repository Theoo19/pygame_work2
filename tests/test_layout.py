import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pytest

from pygame_work2.common.constants import Align
from pygame_work2.geometry.shapes import Rect
from pygame_work2.layout import (Anchor as LayoutAnchor, Default as LayoutDefault, Fill as LayoutFill,
                                 Fraction as LayoutFraction, Left as LayoutLeftAbove, MiddleX as LayoutMiddle,
                                 Right as LayoutRightBelow)


def make(layout_type, *args, width=20, x=0):
    """Create a box with a layout of the given type and align it in an area from x=50 to x=150."""
    box = Rect(x, 0, width, 10)
    layout = layout_type(box, *args)
    layout.align_x(100, 50)
    return box, layout


@pytest.mark.parametrize("layout_type, args, expected_x", [
    (LayoutLeftAbove, (), 50),
    (LayoutLeftAbove, (5,), 55),
    (LayoutMiddle, (), 90),
    (LayoutRightBelow, (), 130),
    (LayoutRightBelow, (-5,), 125),
    (LayoutFraction, (0, (1, 4)), 65),         # centred on 50 + 25
    (LayoutAnchor, (0, 0.5, 0), 100),          # left edge on the middle of the area
])
def test_anchor_positions(layout_type, args, expected_x):
    assert make(layout_type, *args)[0].x == expected_x


def test_layouts_work_on_the_y_axis():
    box = Rect(0, 0, 20, 10)
    LayoutMiddle(box).align_y(100, 50)
    assert box.y == 95


def test_default_layout_keeps_position():
    assert make(LayoutDefault, x=7)[0].x == 7


def test_align_from_rect_uses_the_rect_as_area():
    box, area = Rect(0, 0, 20, 10), Rect(50, 30, 100, 40)
    LayoutMiddle(box).align_from_rect_x(area)
    LayoutMiddle(box).align_from_rect_y(area)
    assert (box.x, box.y) == (90, 45)


@pytest.mark.parametrize("layout_type, args, edge", [
    (LayoutLeftAbove, (), lambda b: b.x),
    (LayoutMiddle, (), lambda b: b.x + b.width / 2),
    (LayoutRightBelow, (), lambda b: b.x2),
    (LayoutFraction, (0, (1, 4)), lambda b: b.x + b.width / 2),
])
def test_resize_keeps_the_anchor_in_place(layout_type, args, edge):
    box, layout = make(layout_type, *args)
    before = edge(box)
    box.set_width(40)
    layout.update_alignment_x(20)
    assert edge(box) == before


def test_fill_stretches_across_the_area():
    box, _ = make(LayoutFill, 10, -10)
    assert (box.x, box.width) == (60, 80)


@pytest.mark.parametrize("setter, value", [("set_offset_1_x", 30), ("set_offset_2_x", -30)])
def test_fill_offset_setters_match_a_fresh_layout(setter, value):
    box, layout = make(LayoutFill, 10, -10)
    getattr(layout, setter)(value)
    after_setter = (box.x, box.width)
    layout.align_x(100, 50)
    assert after_setter == (box.x, box.width)


def test_anchor_offset_setter_matches_a_fresh_layout():
    box, layout = make(LayoutMiddle)
    layout.set_offset_x(15)
    after_setter = box.x
    layout.align_x(100, 50)
    assert after_setter == box.x == 105


@pytest.mark.parametrize("value, layout_type", [
    (0, LayoutDefault), (Align.LEFT, LayoutLeftAbove), (Align.ABOVE, LayoutLeftAbove), (3, LayoutMiddle),
    (Align.RIGHT, LayoutRightBelow), (Align.BELOW, LayoutRightBelow), (Align.FILL, LayoutFill),
])
def test_from_variable(value, layout_type):
    box = Rect(0, 0, 20, 10)
    layout = LayoutDefault.from_variable(value, box)
    assert type(layout) is layout_type and layout.shape is box


def test_from_variable_returns_an_existing_layout_unchanged():
    box = Rect(0, 0, 20, 10)
    layout = LayoutMiddle(box, 4)
    assert LayoutDefault.from_variable(layout, box) is layout
