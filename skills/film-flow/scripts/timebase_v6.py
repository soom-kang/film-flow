"""Exact presentation times, expressed in seconds unless named otherwise."""

from bisect import bisect_right
from fractions import Fraction
from math import ceil, floor


def require(ok, why):
    if not ok:
        raise ValueError(why)


def q(value):
    require(type(value) in (str, int, Fraction), "missing or inexact time")
    try:
        return Fraction(value)
    except ZeroDivisionError as exc:
        raise ValueError("invalid denominator") from exc


class Grid:
    def __init__(self, pts, end):
        self.pts = tuple(map(q, pts))
        self.end = q(end)
        require(
            self.pts and self.end > self.pts[-1] and all(a < b for a, b in zip(self.pts, self.pts[1:])),
            "invalid presentation grid",
        )

    def at(self, t):
        require(self.pts[0] <= q(t) < self.end, "outside source")
        return bisect_right(self.pts, q(t)) - 1


def source_at(pts, end, t):
    return Grid(pts, end).at(t)


def audio_boundary(t, sample_rate, offset):
    require(type(sample_rate) is int and sample_rate > 0, "bad sample rate")
    return floor((q(t) - q(offset)) * sample_rate + Fraction(1, 2))


def protection_span(a, b, fps, frames):
    require(q(a) < q(b) and q(fps) > 0 and type(frames) is int and frames > 0, "bad protection span")

    def clamp(i):
        return min(frames, max(0, i))

    return clamp(floor(q(a) * q(fps))), clamp(ceil(q(b) * q(fps)))


def srt_ms(t):
    return audio_boundary(t, 1000, 0)


def quantize(cues, duration):
    out = []
    last = 0
    for a, b, text in cues:
        start, end = srt_ms(a), srt_ms(b)
        require(
            0 <= q(a) < q(b) <= q(duration)
            and last <= start < end <= q(duration) * 1000
            and isinstance(text, str)
            and text.strip(),
            "invalid subtitle",
        )
        out.append([start, end, text])
        last = end
    return out
