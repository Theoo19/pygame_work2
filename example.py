import pygame
from pygame import Color
from pygame_work2.logic.constants import MouseButton
from pygame_work2.change import layout
from pygame_work2.pc_input.mouse import Mouse
from pygame_work2.pc_output.display import Display
from pygame_work2.pc_output.pages import Application, Page
from pygame_work2.shapes.button import RectButton


@Mouse.new_down(MouseButton.LEFT)
def test_1(*events):
    print("The left mouse button has been clicked down!")

@Mouse.new_down(MouseButton.RIGHT)
def test_2(*events):
    print("The right mouse button has been clicked down!")
    print(events)

@Mouse.new_pressed(MouseButton.LEFT, MouseButton.RIGHT)
def test_3(*events):
    print("Both are pressed!")


def main():
    Application.init("main")
    Display.set_mode(600, 600, resizable=True)
    Display.clear_icon()
    Display.set_caption("Example")

    button1 = RectButton(10, 10, 200, 50, Color(255, 0, 0), None, None, None, None)
    button2 = RectButton(0, 0, 200, 50, Color(0, 255, 0), None, None, None, None)
    layout1 = layout.Right(button1)
    layout2 = layout.MiddleX(button2)
    layout3 = layout.Bottom(button2)

    page = Page("main", [button1, button2], [layout1, layout2, layout3])

    Application.add_page(page)
    Application.loop()
    Application.quit()


if __name__ == '__main__':
    main()
