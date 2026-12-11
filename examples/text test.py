from random import randint

from pygame_work2.logic.constants import Default, Format
from pygame_work2.logic.layout import LayoutFill
from pygame_work2.pc_output.display import Display
from pygame_work2.pc_output.pages import Application, Page
from pygame_work2.shapes.basic import Text
from pygame_work2.shapes.collection import RowsGroup


def main():
    Application.init("main")
    Display.set_mode(600, 600, resizable=True)
    Display.clear_icon()
    Display.set_caption("Testing")

    Default.pt = 60

    text = "Pegasus & Joris en de Draak - De Magische Klok - Efteling".split()
    r1 = list(Text(0, 0, 0, 0, Default.pt, Default.font, [[content]]) for content in text)
    width = r1[0].font.render(" ", True, (0, 0, 0)).get_width()

    g1 = RowsGroup(0, 0, LayoutFill(20, -20), 0, r1, 0, Format.middle, Format.below, True, width)

    page = Page("main", [g1])

    Application.add_page(page)
    Application.loop()
    Application.quit()


if __name__ == '__main__':
    main()
