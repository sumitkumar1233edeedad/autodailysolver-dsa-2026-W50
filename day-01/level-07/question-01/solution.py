from typing import List

def rotate(matrix: List[List[int]]) -> None:
    """
    Rotate the given n x n matrix 90 degrees clockwise in-place.
    The algorithm works in two steps:
    1. Transpose the matrix (swap matrix[i][j] with matrix[j][i] for i < j).
    2. Reverse each row of the transposed matrix.
    This achieves a clockwise rotation while using only O(1) extra space.
    """
    n = len(matrix)
    # Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    # Reverse each row
    for row in matrix:
        row.reverse()