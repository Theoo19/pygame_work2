from pygame import font as pg_font

__all__ = ["load", "load_from_style", "Fonts"]


def load(font_name, pt, bold, italic, underline, strikethrough):
    if not pg_font.get_init(): pg_font.init()

    if font_name in Fonts:
        font = pg_font.Font(Fonts[font_name], pt)
        font.set_bold(bold)
        font.set_italic(italic)
    else:
        font = pg_font.SysFont(font_name, pt, bold, italic)

    font.set_underline(underline)
    font.set_strikethrough(strikethrough)
    return font


def load_from_style(style):
    return load(style.font, style.pt, style.bold, style.italic, style.underline, style.strikethrough)


Fonts = {}
