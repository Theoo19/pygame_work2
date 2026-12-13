"""
import pygame
from pygame_work2.application import Application
from pygame_work2.output.display import Display
from pygame_work2.scene import Scene

pygame.init()
display = Display(width, height, caption=caption)

scene = Scene()
scene.shapes = [...]

Application(display).run(scene)
"""
from . import application, change, logic, mathematics, physics, controls, output, scene, shapes

__all__ = ["application", "change", "logic", "mathematics", "physics", "controls", "output", "scene", "shapes"]
