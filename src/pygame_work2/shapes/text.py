from pygame import Color
from dataclasses import dataclass, replace, field

from ..assets.fonts import load_from_style
from .surface import SurfaceRect
from .style import TextStyle

__all__ = ["Span", "Text", "RichText"]


@dataclass(frozen=True)
class Span:
    content: str
    style: TextStyle

    def replace(self, **changes): return replace(self, **changes)


class Text(SurfaceRect):
    def __init__(self, x, y, text_span):
        super().__init__(x, y, 0, 0)
        self._span = text_span
        self._ascent = 0

        self._render()

    def _render(self):
        font = load_from_style(self.style)
        self._ascent = font.get_ascent()
        self._replace_surface(font.render(self.content, self.style.antialiasing, self.style.color))

    def set_span(self, text_span):
        self._span = text_span
        self._render()

    def set_content(self, content):
        self.set_span(self.span.replace(content=content))

    def set_style(self, style):
        self.set_span(self.span.replace(style=style))

    @property
    def span(self): return self._span
    @span.setter
    def span(self, value): self.set_span(value)

    @property
    def content(self): return self._span.content
    @content.setter
    def content(self, value): self.set_content(value)

    @property
    def style(self): return self._span.style
    @style.setter
    def style(self, value): self.set_style(value)

    @property
    def ascent(self): return self._ascent


class RichText(SurfaceRect):
    def __init__(self, x, y, spans):
        super().__init__(x, y, 0, 0)
        self._spans = tuple()
        self.set_spans(spans)

    def _render(self):
        texts = [Text(0, 0, span) for span in self._spans]
        baseline = max((text.ascent for text in texts), default=0)

        x = 0
        y2 = 0
        for text in texts:
            text.set_pos(x, baseline - text.ascent)
            x += text.width
            y2 = max(y2, text.y2)

        self.set_size(x, y2)

        self.surface.fill(Color(0, 0, 0, 0))
        for text in texts: self.surface.blit(text.surface, text.pos)

    def set_spans(self, spans):
        self._spans = tuple(spans)
        self._render()

    def set_span(self, index, span):
        spans = list(self._spans)
        spans[index] = span
        self.set_spans(spans)

    @property
    def spans(self): return self._spans
    @spans.setter
    def spans(self, value): self.set_spans(value)
