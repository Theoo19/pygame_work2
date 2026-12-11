from pygame import display, RESIZABLE, FULLSCREEN, NOFRAME, SRCALPHA, error, Surface, Color
from pygame.image import load
from ctypes import windll

__all__ = ["Display"]


class Display:
    surface = None
    width = 500
    height = 500

    min_width = 0
    min_height = 0

    max_width = -1
    max_height = -1

    default_width = 500
    default_height = 500

    flags = set()

    reset_background = True

    __windowed_width = width
    __windowed_height = height

    __fullscreen_width = windll.user32.GetSystemMetrics(0)
    __fullscreen_height = windll.user32.GetSystemMetrics(1)

    @staticmethod
    def _update_size():
        return display.set_mode((Display.width, Display.height), sum(Display.flags))

    @staticmethod
    def _update_fullscreen():
        Display.__windowed_width = Display.width
        Display.__windowed_height = Display.height
        return display.set_mode((Display.__fullscreen_width, Display.__fullscreen_height), FULLSCREEN)

    @staticmethod
    def _update_windowed():
        Display.width = Display.__windowed_width
        Display.height = Display.__windowed_height
        return Display._update_size()

    @staticmethod
    def set_mode(width, height, resizable=False, fullscreen=False, noframe=False, reset_background=True):
        Display.width = width
        Display.height = height
        Display.reset_background = reset_background

        if resizable:
            Display.flags.add(RESIZABLE)
        if fullscreen:
            Display.flags.add(FULLSCREEN)
        if noframe:
            Display.flags.add(NOFRAME)
        Display.surface = Display._update_size()

    @staticmethod
    def set_width(width):
        if width < Display.min_width:
            Display.width = Display.min_width
        elif Display.max_width != -1 and width > Display.max_width:
            Display.width = Display.max_width
        else:
            Display.width = width
        Display.surface = Display._update_size()

    @staticmethod
    def set_height(height):
        if height < Display.min_height:
            Display.height = Display.min_height
        elif Display.max_height != -1 and height > Display.max_height:
            Display.height = Display.max_height
        else:
            Display.height = height
        Display.surface = Display._update_size()

    @staticmethod
    def set_size(width, height):
        if width < Display.min_width:
            Display.width = Display.min_width
        elif Display.max_width != -1 and width > Display.max_width:
            Display.width = Display.max_width
        else:
            Display.width = width
        if height < Display.min_height:
            Display.height = Display.min_height
        elif Display.max_height != -1 and height > Display.max_height:
            Display.height = Display.max_height
        else:
            Display.height = height
        Display.surface = Display._update_size()

    @staticmethod
    def set_min_width(min_width):
        Display.min_width = min_width
        Display.set_width(Display.width)

    @staticmethod
    def set_min_height(min_height):
        Display.min_height = min_height
        Display.set_height(Display.height)

    @staticmethod
    def set_min_size(min_width, min_height):
        Display.min_width = min_width
        Display.min_height = min_height
        Display.set_size(Display.width, Display.height)

    @staticmethod
    def set_max_width(max_width):
        Display.max_width = max_width
        Display.set_width(Display.width)

    @staticmethod
    def set_max_height(max_height):
        Display.max_height = max_height
        Display.set_height(Display.height)

    @staticmethod
    def set_max_size(max_width, max_height):
        Display.max_width = max_width
        Display.max_height = max_height
        Display.set_size(Display.width, Display.height)

    @staticmethod
    def set_default_width():
        Display.set_width(Display.default_width)

    @staticmethod
    def set_default_height():
        Display.set_height(Display.default_height)

    @staticmethod
    def set_default_size():
        Display.set_size(Display.default_width, Display.default_height)

    @staticmethod
    def disable_max_width():
        Display.max_width = -1

    @staticmethod
    def disable_max_height():
        Display.max_height = -1

    @staticmethod
    def disable_max_size():
        Display.disable_max_width()
        Display.disable_max_height()

    @staticmethod
    def set_resizable(resizable):
        if resizable:
            Display.flags.add(RESIZABLE)
            Display.surface = Display._update_size()
        else:
            try:
                Display.flags.remove(RESIZABLE)
                Display.surface = Display._update_size()
            except KeyError:
                pass

    @staticmethod
    def set_fullscreen(fullscreen):
        if fullscreen:
            Display.flags.add(FULLSCREEN)
            Display._update_fullscreen()
        else:
            try:
                Display.flags.remove(FULLSCREEN)
                Display._update_windowed()
            except KeyError:
                pass

    @staticmethod
    def set_noframe(noframe):
        if noframe:
            Display.flags.add(NOFRAME)
            Display.surface = Display._update_size()
        else:
            try:
                Display.flags.remove(NOFRAME)
                Display.surface = Display._update_size()
            except KeyError:
                pass

    @staticmethod
    def load_icon(filename):
        try:
            display.set_icon(load(filename))
        except error:
            print("Error: icon couldn't be loaded")

    @staticmethod
    def clear_icon():
        surface = Surface((50, 50), SRCALPHA)
        surface.fill(Color(255, 255, 255, 1))
        display.set_icon(surface)

    @staticmethod
    def set_caption(title, icontitle=""):
        display.set_caption(title, icontitle)

    @staticmethod
    def toggle_fullscreen():
        Display.set_fullscreen(not Display.get_fullscreen())

    @staticmethod
    def get_resizable():
        return RESIZABLE in Display.flags

    @staticmethod
    def get_fullscreen():
        return FULLSCREEN in Display.flags

    @staticmethod
    def get_noframe():
        return NOFRAME in Display.flags

    @staticmethod
    def fill(color):
        if Display.reset_background:
            Display.surface.fill(color)

    @staticmethod
    def flip():
        if display.get_active():
            display.flip()

    @staticmethod
    def update(rects):
        if display.get_active():
            display.update(rects)

    @staticmethod
    def update_shapes_layout(layouts):
        for layout in layouts:
            if layout is not None:
                layout.align(Display.width, Display.height)
