from pygame import Vector2 as Point

from pygame_work2.geometry.shapes import Circle


def test_truediv_returns_new_point_and_leaves_original():
    p = Point(10, 10)
    q = p / 2

    assert (p.x, p.y) == (10, 10)
    assert (q.x, q.y) == (5, 5)


def test_move_radius_adds_delta_once():
    c = Circle(0, 0, 10)
    c.move_radius(5)

    assert c.radius == 15
    assert (c.width, c.height) == (30, 30)
    assert (c.x2, c.y2) == (30, 30)


def test_set_radius_updates_middle():
    c = Circle(0, 0, 10)
    c.set_radius(20)

    assert (c.xm, c.ym) == (20, 20)


def test_resizing_via_width_keeps_middle_in_sync():
    c = Circle(0, 0, 10)
    c.set_width(40)

    assert c.radius == 20
    assert (c.xm, c.ym) == (20, 20)
