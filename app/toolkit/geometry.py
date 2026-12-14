"""Geometry utilities.

Provides basic geometric calculations for 2‑D points.
"""

from __future__ import annotations

import math
from typing import Sequence, Tuple, Union

Number = Union[int, float]
Point2D = Tuple[Number, Number]
Rect = Tuple[Number, Number, Number, Number]  # (x1, y1, x2, y2)


def distance_2d(p1: Point2D, p2: Point2D) -> float:
    """Return Euclidean distance between two 2‑D points.

    Args:
        p1: (x, y) coordinates of the first point.
        p2: (x, y) coordinates of the second point.

    Returns:
        The Euclidean distance as a float.
    """
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    return math.hypot(dx, dy)


def manhattan_distance(p1: Point2D, p2: Point2D) -> float:
    """Return Manhattan (L1) distance between two 2‑D points.

    The Manhattan distance is the sum of the absolute differences of the
    Cartesian coordinates.

    Args:
        p1: (x, y) coordinates of the first point.
        p2: (x, y) coordinates of the second point.

    Returns:
        The Manhattan distance as a float.
    """
    dx = abs(p2[0] - p1[0])
    dy = abs(p2[1] - p1[1])
    return float(dx + dy)


def haversine(
    p1: Tuple[Number, Number],
    p2: Tuple[Number, Number],
    radius: float = 6371.0,
) -> float:
    """Return the great‑circle distance between two points on a sphere.

    Args:
        p1: (latitude, longitude) in decimal degrees.
        p2: (latitude, longitude) in decimal degrees.
        radius: Radius of the sphere (default is Earth's mean radius in km).

    Returns:
        Distance between the two points along the surface of the sphere.
    """
    lat1, lon1 = map(math.radians, p1)
    lat2, lon2 = map(math.radians, p2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))
    return radius * c


def point_in_rect(point: Point2D, rect: Rect) -> bool:
    """Check if a point lies within a rectangle (inclusive).

    Args:
        point: (x, y) coordinates of the point.
        rect: (x1, y1, x2, y2) where (x1, y1) is the lower‑left corner and
              (x2, y2) is the upper‑right corner.

    Returns:
        True if the point is inside the rectangle or on its edge.
    """
    x, y = point
    x1, y1, x2, y2 = rect
    return x1 <= x <= x2 and y1 <= y <= y2


def polygon_perimeter(vertices: Sequence[Point2D]) -> float:
    """Return the perimeter of a polygon defined by its vertices.

    The polygon is assumed to be closed; the function adds the distance
    between the last vertex and the first. For fewer than two vertices,
    the perimeter is defined as 0.0.

    Args:
        vertices: Sequence of (x, y) points defining the polygon in order.

    Returns:
        The perimeter length as a float.
    """
    if len(vertices) < 2:
        return 0.0

    perimeter = 0.0
    prev = vertices[0]
    for cur in vertices[1:]:
        perimeter += distance_2d(prev, cur)
        prev = cur
    # close the polygon
    perimeter += distance_2d(prev, vertices[0])
    return perimeter
