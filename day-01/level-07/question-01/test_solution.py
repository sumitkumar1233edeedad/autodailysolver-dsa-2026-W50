import unittest
from typing import List

def rotate(matrix: List[List[int]]) -> None:
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()

class TestRotateImage(unittest.TestCase):
    def test_3x3_example(self):
        matrix = [[1,2,3],[4,5,6],[7,8,9]]
        expected = [[7,4,1],[8,5,2],[9,6,3]]
        rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_4x4_example(self):
        matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
        expected = [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]
        rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_1x1(self):
        matrix = [[42]]
        expected = [[42]]
        rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_2x2(self):
        matrix = [[1,2],[3,4]]
        expected = [[3,1],[4,2]]
        rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_negative_values(self):
        matrix = [[-1, -2], [-3, -4]]
        expected = [[-3, -1], [-4, -2]]
        rotate(matrix)
        self.assertEqual(matrix, expected)

if __name__ == "__main__":
    unittest.main()