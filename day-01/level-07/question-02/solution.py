from typing import List

def setZeroes(matrix: List[List[int]]) -> None:
    """
    Modifies the input matrix in-place such that if an element is 0,
    its entire row and column are set to 0.
    """
    if not matrix or not matrix[0]:
        return
    rows, cols = len(matrix), len(matrix[0])
    
    # Determine if first row and column need to be zeroed
    first_row_zero = any(matrix[0][j] == 0 for j in range(cols))
    first_col_zero = any(matrix[i][0] == 0 for i in range(rows))
    
    # Use first row and column as markers
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0
    
    # Zero out cells based on markers
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    
    # Zero out first row if needed
    if first_row_zero:
        for j in range(cols):
            matrix[0][j] = 0
    
    # Zero out first column if needed
    if first_col_zero:
        for i in range(rows):
            matrix[i][0] = 0
