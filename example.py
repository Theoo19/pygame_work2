import pygame
from pygame import Color
from pygame_work2.logic.constants import MouseButton
from pygame_work2.change import layout
from pygame_work2.pc_output.display import Display
from pygame_work2.pc_output.pages import Application, Scene
from pygame_work2.shapes.button import RectButton


def main():
    pygame.init()

    # Create scene
    button1 = RectButton(10, 10, 200, 50, Color(255, 0, 0), None, None, None, None)
    button2 = RectButton(0, 0, 200, 50, Color(0, 255, 0), None, None, None, None)

    scene = Scene()
    scene.shapes = [button1, button2]

    # Initiate display
    display = Display(600, 600, resizable=True)
    display.clear_icon_surface()
    display.set_caption("Example")

    # Initiate application and run
    application = Application(display)
    application.run(scene)


if __name__ == '__main__':
    main()
