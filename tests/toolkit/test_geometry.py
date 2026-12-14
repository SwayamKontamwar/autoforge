import pytest

from app.toolkit.geometry import distance_2d, point_in_rect, polygon_perimeter


def test_distance_2d_typical() -> None:
    assert distance_2d((0, 0), (3, 4)) == 5.0


def test_distance_2d_edge_cases() -> None:
    # Same point yields zero distance
    assert distance_2d((1.5, -2.5), (1.5, -2.5)) == 0.0
    # Negative coordinates
    assert distance_2d((-1, -1), (2, 3)) == pytest.approx(5.0)


def test_point_in_rect_basic() -> None:
    # Inside rectangle
    assert point_in_rect((0.5, 0.5), (0, 0, 1, 1)) is True
    # On edge should be considered inside
    assert point_in_rect((0, 0), (0, 0, 1, 1)) is True
    # Outside rectangle
    assert point_in_rect((2, 2), (0, 0, 1, 1)) is False


def test_polygon_perimeter_typical() -> None:
    # Triangle with sides 3, 4, 5
    triangle = [(0, 0), (3, 0), (3, 4)]
    assert polygon_perimeter(triangle) == pytest.approx(12.0)

    # Square of side length 2
    square = [(0, 0), (2, 0), (2, 2), (0, 2)]
    assert polygon_perimeter(square) == pytest.approx(8.0)


def test_polygon_perimeter_edge_cases() -> None:
    # No vertices
    assert polygon_perimeter([]) == 0.0
    # Single vertex
    assert polygon_perimeter([(1, 1)]) == 0.0
