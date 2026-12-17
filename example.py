import pygame
from pygame import Color
from pygame_work2 import layout
from pygame_work2.common.constants import Default
from pygame_work2.core.output.display import Display
from pygame_work2.core.application import Application
from pygame_work2.core.scene import Scene
from pygame_work2.shapes import basic, text
from pygame_work2.shapes.style import ShapeStyle, TextStyle


def main():
    pygame.init()

    # Create scene
    style1 = ShapeStyle(Color(255, 0, 0), Color(0, 0, 0), 5, 10)

    rect1 = basic.StyleRect(0, 0, 100, 100, style1)
    circ1 = basic.StyleCircle(0, 0, 50, style1)

    Default.font = "Cambria"
    Default.pt = 50

    span1 = text.Span("Red ", TextStyle(Color(255, 0, 0)))

    Default.font = "Comic Sans"

    span2 = text.Span("Yellow ", TextStyle(Color(255, 255, 0)))
    span3 = text.Span("Green ", TextStyle(Color(0, 255, 0),))
    span4 = text.Span("Cyan ", TextStyle(Color(0, 255, 255), pt=20))

    Default.font = "Times New Roman"

    span5 = text.Span("Blue ", TextStyle(Color(0, 0, 255)))
    span6 = text.Span("Magenta", TextStyle(Color(255, 0, 255)))

    spans = [span1, span2, span3, span4, span5, span6]

    text1 = text.Text(200, 200, span4)
    text2 = text.RichText(50, 50, spans)

    # pol1 = basic.StylePolygon([(10, 10), (200, 40), (100, 200), (100, 150), (20, 40)], Color(0, 255, 0))

    layout1 = layout.Right(rect1)
    layout2 = layout.MiddleY(text1)
    layout3 = layout.MiddleX(circ1)
    layout4 = layout.MiddleY(circ1, 50)

    layout5 = layout.Right(text2)
    layout6 = layout.MiddleX(text1)

    scene = Scene()
    scene.shapes = [rect1, circ1, text1, text2]
    scene.layouts = [layout1, layout2, layout3, layout4, layout5, layout6]

    # Initiate display
    display = Display(600, 600, resizable=True)
    display.clear_icon_surface()
    display.set_caption("Example")

    # Initiate application and run
    application = Application(display)
    application.run(scene)


if __name__ == '__main__':
    main()
