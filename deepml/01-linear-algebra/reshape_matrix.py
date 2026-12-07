"""
Deep-ML #3: Reshape Matrix (Easy) - Linear Algebra
https://www.deep-ml.com/problems/3

Approach: a reshape is only valid when the total element count is preserved
(rows * cols == new_rows * new_cols). If not, return []. Otherwise let numpy
reshape the row-major flattened data and convert back with tolist().
Time: O(m * n), Space: O(m * n).
"""

import numpy as np


def reshape_matrix(
    a: list[list[int | float]], new_shape: tuple[int, int]
) -> list[list[int | float]]:
    """
    Reshape a 2D matrix into new_shape, or return [] if impossible.

    Args:
        a: A 2D matrix of shape (m, n)
        new_shape: Target (rows, cols)

    Returns:
        The reshaped matrix as a Python list, or [] if sizes don't match.
    """
    arr = np.array(a)
    rows, cols = new_shape
    if rows * cols != arr.size:
        return []
    return arr.reshape(rows, cols).tolist()


def _test():
    assert reshape_matrix([[1, 2, 3, 4], [5, 6, 7, 8]], (4, 2)) == [
        [1, 2], [3, 4], [5, 6], [7, 8]
    ]
    assert reshape_matrix([[1, 2, 3, 4], [5, 6, 7, 8]], (1, 8)) == [
        [1, 2, 3, 4, 5, 6, 7, 8]
    ]
    assert reshape_matrix([[1, 2], [3, 4]], (3, 2)) == []
    print("reshape_matrix: all tests passed")


if __name__ == "__main__":
    _test()
