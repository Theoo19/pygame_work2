import os

# Run pygame without opening a real window or audio device.
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def test_package_imports():
    from pygame_work2.application import Application
    from pygame_work2.output.display import Display
    from pygame_work2.scene import Scene
    from pygame_work2.shapes.basic import FilledRect

    assert Application and Scene and Display and FilledRect


def test_star_import_exports_only_subpackages():
    namespace = {}
    exec("from pygame_work2 import *", namespace)
    public = {name for name in namespace if not name.startswith("_")}

    assert public == {"application", "change", "logic", "mathematics", "particles", "controls", "output",
                      "scene", "shapes"}


def test_subpackage_star_import_exports_only_modules():
    namespace = {}
    exec("from pygame_work2.shapes import *", namespace)
    public = {name for name in namespace if not name.startswith("_")}

    assert "basic" in public
    assert "FilledRect" not in public


def test_no_standard_library_names_are_shadowed():
    import pygame_work2

    for name in ("math", "time", "event", "modules", "experimental"):
        assert not hasattr(pygame_work2, name), name
