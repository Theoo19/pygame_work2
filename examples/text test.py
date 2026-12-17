from pygame_work2.common.constants import Align, Default
from pygame_work2.core.output.display import Display
from pygame_work2.core.application import Application
from pygame_work2.core.scene import Page
from pygame_work2.shapes.surface import Text
from pygame_work2.shapes.collection import RowsGroup


def main():
    Application.init("main")
    Display.set_mode(600, 600, resizable=True)
    Display.clear_icon()
    Display.set_caption("Testing")

    Default.pt = 60

    text = "Pegasus & Joris en de Draak - De Magische Klok - Efteling".split()
    r1 = list(Text(0, 0, Default.pt, Default.font, [[content]]) for content in text)
    width = r1[0].font.render(" ", True, (0, 0, 0)).get_width()

    g1 = RowsGroup(20, 0, r1, Display.width - 40, Align.MIDDLE, Align.BELOW, True, width)

    page = Page("main", [g1])

    Application.add_page(page)
    Application.loop()
    Application.quit()


if __name__ == '__main__':
    main()
