"""Number‑related utility functions for the autoforge toolkit.

Provides:
* ``clamp`` – constrain a numeric value to an inclusive ``min_``/``max_`` range.
* ``lerp`` – linearly interpolate between two values.
* ``inverse_lerp`` – compute the interpolation factor for a value within a range.
* ``round_to`` – round a number to the nearest multiple of a step.
* ``sign`` – return the sign of a number as -1, 0, or 1.
"""

from __future__ import annotations

from typing import Union

Number = Union[int, float]


def clamp(value: Number, min_: Number, max_: Number) -> Number:
    """Clamp *value* to the inclusive range ``[min_, max_]``.

    Raises:
        ValueError: If ``min_`` is greater than ``max_``.
    """
    if min_ > max_:
        raise ValueError("min_ must not be greater than max_")
    if value < min_:
        return min_
    if value > max_:
        return max_
    return value


def lerp(start: Number, end: Number, t: Number) -> Number:
    """Linearly interpolate between ``start`` and ``end`` by factor ``t``."""
    return start + (end - start) * t


def inverse_lerp(start: Number, end: Number, value: Number) -> Number:
    """Return the interpolation factor ``t`` such that ``lerp(start, end, t) == value``.

    Raises:
        ValueError: If ``start`` and ``end`` are equal (division by zero).
    """
    if start == end:
        raise ValueError("start and end must be different")
    return (value - start) / (end - start)


def round_to(value: Number, step: Number) -> Number:
    """Round *value* to the nearest multiple of *step*.

    Raises:
        ValueError: If ``step`` is zero.
    """
    if step == 0:
        raise ValueError("step must not be zero")
    return round(value / step) * step


def sign(value: Number) -> int:
    """Return the sign of *value*.

    Returns:
        -1 if ``value`` is less than zero,
         0 if ``value`` is exactly zero,
         1 if ``value`` is greater than zero.
    """
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0


__all__ = [
    "clamp",
    "lerp",
    "inverse_lerp",
    "round_to",
    "sign",
]
