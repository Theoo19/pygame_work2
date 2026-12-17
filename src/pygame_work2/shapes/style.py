from dataclasses import dataclass, replace, field
from pygame import Color

from ..common.constants import Default

__all__ = ["ShapeStyle", "TextStyle"]


@dataclass(frozen=True)
class ShapeStyle:
    fill: Color | None = None
    outline: Color | None = None
    linewidth: int = field(default_factory=lambda: Default.linewidth)
    border_radius: int = field(default_factory=lambda: Default.border_radius)

    def replace(self, **changes): return replace(self, **changes)


@dataclass(frozen=True)
class TextStyle:
    color: Color = field(default_factory=lambda: Color(Default.text_color))
    font: str = field(default_factory=lambda: Default.font)
    pt: int = field(default_factory=lambda: Default.pt)
    bold: bool = field(default_factory=lambda: Default.bold)
    italic: bool = field(default_factory=lambda: Default.italic)
    underline: bool = field(default_factory=lambda: Default.underline)
    strikethrough: bool = field(default_factory=lambda: Default.strikethrough)
    antialiasing: bool = field(default_factory=lambda: Default.antialiasing)

    def replace(self, **changes): return replace(self, **changes)
