import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
        ([4], [4]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
        (["pear", "apple", "orange"], ["apple", "orange", "pear"]),
    ],
)
def test_bubble_sort(values, expected):
    original_id = id(values)

    result = bubble_sort(values)

    assert id(result) == original_id
    assert result == expected


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, -3, 4], 29),
        ([], 0),
        ([5], 25),
        ((1.5, 2.5), 8.5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == pytest.approx(expected)
