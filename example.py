import pygame
from pygame import Color, mouse
from pygame_work2.change import layout
from pygame_work2.output.display import Display
from pygame_work2.application import Application
from pygame_work2.scene import Scene
from pygame_work2.shapes.button import RectButton
from pygame_work2.mathematics.geometry import Rect, Polygon


class FilledRect(Rect):
    def __init__(self, x, y, width, height, color):
        super().__init__(x, y, width, height)
        self.color = color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self)

    def tick(self, application): pass


class FilledPolygon(Polygon):
    def __init__(self, points, color):
        super().__init__(points)
        self.color = color

    def draw(self, surface):
        pygame.draw.polygon(surface, self.color, self.points)

    def tick(self, application):
        left = application.mouse.left
        degrees = int(left.get_timer().get_counter() / 60) % 60

        if left.get_pressed():
            self.rotate(degrees)
        if application.mouse.right.get_pressed():
            self.rotate(5)
        if application.mouse.middle.get_pressed():
            self.rotate(-7)

        if self.collide_point(pygame.Vector2(pygame.mouse.get_pos())):
            self.color = Color(0, 0, 255)

        if application.mouse.scroll_down.get_press_up():
            self.color = Color(0, 255, 0)


def main():
    pygame.init()

    # Create scene
    # button1 = RectButton(10, 10, 200, 50, Color(255, 0, 0), None, None, None, None)
    # button2 = RectButton(0, 0, 200, 50, Color(0, 255, 0), None, None, None, None)
    rect1 = FilledRect(0, 0, 100, 100, Color(255, 0, 0))
    pol1 = FilledPolygon([(10, 10), (200, 40), (100, 200), (100, 150), (20, 40)], Color(0, 255, 0))

    layout1 = layout.Right(rect1)
    layout2 = layout.MiddleY(rect1)

    # layout1 = layout.Right(button1)
    # layout2 = layout.MiddleX(button2)
    # layout3 = layout.MiddleY(button2, offset=-50)

    scene = Scene()
    scene.shapes = [pol1, rect1]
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
