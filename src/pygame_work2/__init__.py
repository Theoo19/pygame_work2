"""
import pygame
from pygame_work2.core.application import Application
from pygame_work2.core.output.display import Display
from pygame_work2.core.scene import Scene

pygame.init()
display = Display(width, height, caption=caption)

scene = Scene()
scene.shapes = [...]

Application(display).run(scene)
"""
from . import assets, common, core, geometry, layout, motion, physics, shapes, widgets

__all__ = ["assets", "common", "core", "geometry", "layout", "motion", "physics", "shapes", "widgets"]
