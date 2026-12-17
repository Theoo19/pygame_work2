from math import pi

import pygame
from pygame import Color

from pygame_work2.motion.effect import ColorTransition, Rotate
from pygame_work2.common.constants import MouseButton
from pygame_work2.layout import MiddleX as LayoutMiddle
from pygame_work2.motion.calculus import ParabolaChange
from pygame_work2.geometry import presets as points
from pygame_work2.core.controls.devices import Mouse
from pygame_work2.core.output.display import Display
from pygame_work2.core.application import Application
from pygame_work2.core.scene import Page
from pygame_work2.shapes.basic import FilledPolygon


@Mouse.key_bind_up(MouseButton.LEFT)
def update1():
    main_page = Application.get_page("main")
    star = main_page.shapes[0]
    main_page.timeline.append(Rotate(star, 2*pi, 1 * Application.ticks, ParabolaChange))
    main_page.timeline.append(ColorTransition(star, Color(0, 0, 255), 1 * Application.ticks, ParabolaChange))
    print(star)


@Mouse.key_bind_up(MouseButton.RIGHT)
def update2():
    main_page = Application.get_page("main")
    star = main_page.shapes[0]
    main_page.timeline.append(Rotate(star, -2*pi, 1 * Application.ticks, ParabolaChange))
    main_page.timeline.append(ColorTransition(star, Color(255, 0, 0), 1 * Application.ticks, ParabolaChange))


def main():
    Application.init("main")
    Display.set_mode(500, 500, resizable=True)
    Display.clear_icon()
    pygame.display.set_caption("Testing ground")

    star = FilledPolygon(0, 0, points.star(250, 100, 5), Color(255, 0, 0))
    LayoutMiddle(star).align_x(Display.width)
    LayoutMiddle(star).align_y(Display.height)
    page = Page("main", [star])

    Application.add_page(page)
    Application.loop()
    Application.quit()


if __name__ == '__main__':
    main()
