"""
Deep-ML #2: Transpose of a Matrix (Easy) - Linear Algebra
https://www.deep-ml.com/problems/2

Approach: zip(*a) groups the i-th element of every row together, which is
exactly the i-th column -> the i-th row of the transpose. Convert each tuple
back to a list. An empty matrix transposes to an empty list.
Time: O(m * n), Space: O(m * n).
"""


def transpose_matrix(a: list[list[int | float]]) -> list[list[int | float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.

    Args:
        a: A 2D matrix of shape (m, n)

    Returns:
        The transposed matrix of shape (n, m)
    """
    return [list(col) for col in zip(*a)]


def _test():
    assert transpose_matrix([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose_matrix([[1, 2], [3, 4], [5, 6]]) == [[1, 3, 5], [2, 4, 6]]
    assert transpose_matrix([[7]]) == [[7]]
    print("transpose_matrix: all tests passed")


if __name__ == "__main__":
    _test()
