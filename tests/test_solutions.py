"""Tests for the CodeRun algorithm solutions."""

import pytest

from knight_paths import count_knight_paths
from middle_element import middle_element


@pytest.mark.parametrize(
    ("a", "b", "c", "expected"),
    [
        (1, 2, 3, 2),
        (3, 1, 2, 2),
        (2, 3, 1, 2),
        (-5, -1, -3, -3),
        (7, 7, 2, 7),
        (4, 4, 4, 4),
    ],
)
def test_middle_element(a: int, b: int, c: int, expected: int) -> None:
    assert middle_element(a, b, c) == expected


@pytest.mark.parametrize(
    ("n", "m", "expected"),
    [
        (1, 1, 1),
        (1, 5, 0),
        (5, 1, 0),
        (2, 2, 0),
        (3, 3, 0),
        (2, 3, 1),
        (3, 2, 1),
        (3, 5, 1),
        (5, 3, 1),
        (4, 4, 2),
    ],
)
def test_count_knight_paths(n: int, m: int, expected: int) -> None:
    assert count_knight_paths(n, m) == expected


@pytest.mark.parametrize(("n", "m"), [(0, 1), (1, 0), (0, 0), (-1, 3), (3, -1)])
def test_count_knight_paths_rejects_non_positive_dimensions(
    n: int, m: int
) -> None:
    with pytest.raises(ValueError, match="positive integers"):
        count_knight_paths(n, m)
