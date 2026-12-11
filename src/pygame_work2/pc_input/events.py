from collections import defaultdict
import pygame

__all__ = ["Events"]


class EventsObject:
    def __init__(self):
        self._handlers = defaultdict(list)

    def append(self, event_type, func):
        self._handlers[event_type].append(func)

    def remove(self, event_type, func):
        self._handlers[event_type].remove(func)

    def clear(self, event_type):
        self._handlers[event_type].clear()

    def new(self, event_type):
        def wrapper(func):
            self.append(event_type, func)
            return func
        return wrapper

    def update(self):
        for event in pygame.event.get():
            for func in self._handlers.get(event.type, ()):
                func(event)


Events = EventsObject()
