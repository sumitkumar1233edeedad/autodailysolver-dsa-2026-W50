import unittest
from typing import List

class TestSetZeroes(unittest.TestCase):
    def test_example1(self):
        matrix = [[1,1,1],[1,0,1],[1,1,1]]
        expected = [[1,0,1],[0,0,0],[1,0,1]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)
    
    def test_example2(self):
        matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
        expected = [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)
    
    def test_no_zero(self):
        matrix = [[1,2,3],[4,5,6],[7,8,9]]
        expected = [[1,2,3],[4,5,6],[7,8,9]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)
    
    def test_single_element_zero(self):
        matrix = [[0]]
        expected = [[0]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)
    
    def test_single_element_nonzero(self):
        matrix = [[5]]
        expected = [[5]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)
    
    def test_first_row_zero(self):
        matrix = [[0,1,2],[3,4,5],[6,7,8]]
        expected = [[0,0,0],[0,4,5],[0,7,8]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)
    
    def test_first_col_zero(self):
        matrix = [[1,0,3],[4,5,6],[7,8,9]]
        expected = [[0,0,0],[4,0,6],[7,0,9]]
        setZeroes(matrix)
        self.assertEqual(matrix, expected)

if __name__ == '__main__':
    unittest.main()
