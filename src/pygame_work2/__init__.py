"""
from pygame_work2.pc_output.display import Display
from pygame_work2.pc_output.pages import Application, Page
from pygame_work2.pc_input.keyboard import Keyboard

Application.init("main")
Display.set_mode(width, height)
Display.clear_icon() / Display.load_icon(filename)
Display.set_caption(caption)

Keyboard.set_key_bind_down(function, pygame.K_)

page = Page("main", [])

Application.add_page(page)
Application.loop()
Application.quit()
"""
from . import change, logic, mathematics, particles, pc_input, pc_output, shapes

__all__ = ["change", "logic", "mathematics", "particles", "pc_input", "pc_output", "shapes"]
