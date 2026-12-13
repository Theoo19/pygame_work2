import pygame
from pygame import Color
from pygame_work2.change import layout
from pygame_work2.output.display import Display
from pygame_work2.application import Application
from pygame_work2.scene import Scene
from pygame_work2.shapes.button import RectButton
from pygame_work2.mathematics.shapes import Rect

class FilledRect(Rect):
    def __init__(self, x, y, width, height, color):
        super().__init__(x, y, width, height)
        self.color = color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self)

    def tick(self, application): pass


def main():
    pygame.init()

    # Create scene
    # button1 = RectButton(10, 10, 200, 50, Color(255, 0, 0), None, None, None, None)
    # button2 = RectButton(0, 0, 200, 50, Color(0, 255, 0), None, None, None, None)
    rect1 = FilledRect(0, 0, 100, 100, Color(255, 0, 0))

    layout1 = layout.Right(rect1)
    layout2 = layout.MiddleY(rect1)

    # layout1 = layout.Right(button1)
    # layout2 = layout.MiddleX(button2)
    # layout3 = layout.MiddleY(button2, offset=-50)

    scene = Scene()
    scene.shapes = [rect1]
    scene.layouts = [layout1, layout2]
    # scene.shapes = [button1, button2]
    # scene.layouts = [layout1, layout2, layout3]

    # Initiate display
    display = Display(600, 600, resizable=True)
    display.clear_icon_surface()
    display.set_caption("Example")

    # Initiate application and run
    application = Application(display)
    application.run(scene)


if __name__ == '__main__':
    main()
