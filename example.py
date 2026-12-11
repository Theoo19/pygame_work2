import pygame
from pygame import Color
from pygame_work2.logic.constants import MouseButtonType
from pygame_work2.pc_input.keyboard import Keyboard
from pygame_work2.pc_input.mouse import Mouse
from pygame_work2.pc_output.display import Display
from pygame_work2.pc_output.pages import Application, Page
from pygame_work2.shapes.button import RectButton


@Mouse.key_bind_down(MouseButtonType.left)
def test_1():
    print("The left mouse button has been clicked down!")

@Keyboard.key_bind_down(pygame.K_SPACE)
def test_2():
    print("The space bar has been pressed down!")


def print_1():
    print("This is button 1")


def print_2():
    print("This is button 2")


def main():
    Application.init("main")
    Display.set_mode(600, 600)
    Display.clear_icon()
    Display.set_caption("Example")

    button1 = RectButton(10, 10, 200, 50, 0, 0, Color(255, 0, 0),
                         print_1, None, None, None)
    button2 = RectButton(220, 10, 200, 50, 0, 0, Color(0, 255, 0),
                         None, print_2, None, None)

    page = Page("main", [button1, button2])

    Application.add_page(page)
    Application.loop()
    Application.quit()


if __name__ == '__main__':
    main()
