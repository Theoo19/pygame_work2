from abc import ABC, abstractmethod
from math import pi, sin, cos, log

__all__ = ["Change", "LinearChange", "ParabolaChange", "TrigChange", "ExponentialChange"]


class Change(ABC):
    def __init__(self, difference, ticks):
        self.difference = difference
        self.ticks = ticks

    @abstractmethod
    def curve(self, p): ...

    @abstractmethod
    def d_curve(self, p): ...

    @abstractmethod
    def dd_curve(self, p): ...

    def s(self, t):
        if self.ticks == 0:
            return self.difference
        return self.difference * self.curve(t / self.ticks)

    def v(self, t):
        if self.ticks == 0:
            return 0
        return self.difference / self.ticks * self.d_curve(t / self.ticks)

    def a(self, t):
        if self.ticks == 0:
            return 0
        return self.difference / self.ticks**2 * self.dd_curve(t / self.ticks)

    def step(self, t):
        return self.s(t) - self.s(t - 1)


class LinearChange(Change):
    def curve(self, p): return p
    def d_curve(self, p): return 1
    def dd_curve(self, p): return 0


class ParabolaChange(Change):
    def curve(self, p): return 3 * p**2 - 2 * p**3
    def d_curve(self, p): return 6 * p - 6 * p**2
    def dd_curve(self, p): return 6 - 12 * p


class TrigChange(Change):
    def curve(self, p): return (1 - cos(pi * p)) / 2
    def d_curve(self, p): return pi / 2 * sin(pi * p)
    def dd_curve(self, p): return pi**2 / 2 * cos(pi * p)


class ExponentialChange(Change):
    steepness = 5

    def curve(self, p):
        k = self.steepness
        return (2**(k * p) - 1) / (2**k - 1)

    def d_curve(self, p):
        k = self.steepness
        return k * log(2) * 2**(k * p) / (2**k - 1)

    def dd_curve(self, p):
        k = self.steepness
        return (k * log(2))**2 * 2**(k * p) / (2**k - 1)
