from collections import defaultdict

__all__ = ["FuncBinder",
           "EventFuncBinder",
           "ButtonFuncBinder"]


class FuncBinder:
    def __init__(self):
        self._binds = defaultdict(list)

    def append(self, func, *event_types):
        self._binds[frozenset(event_types)].append(func)

    def remove(self, func, *event_types):
        value = self._binds.get(frozenset(event_types))
        if value is not None: value.remove(func)

    def clear(self, *event_types):
        value = self._binds.get(frozenset(event_types))
        if value is not None: value.clear()

    def new(self, *event_types):
        def wrapper(func):
            self.append(func, *event_types)
            return func
        return wrapper

    def execute(self, event_types, *relevant_events):
        for func in self._binds[event_types]: func(*relevant_events)

    def update(self, *active_events): raise NotImplementedError


class EventFuncBinder(FuncBinder):
    def update(self, *active_events):
        for event in active_events:
            for event_types in self._binds:
                if event.type in event_types:
                    self.execute(event_types, event)


class ButtonFuncBinder(FuncBinder):
    def update(self, *active_events):
        active_event_ids = list(event.type for event in active_events)
        for event_types in self._binds:
            if event_types.issubset(active_event_ids):
                relevant_events = list(event for event in active_events if event.type in event_types)
                self.execute(event_types, *relevant_events)
