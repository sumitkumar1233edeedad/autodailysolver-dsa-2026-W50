import unittest

class TestMergeSortedArray(unittest.TestCase):
    def test_example_1(self):
        nums1 = [1,2,3,0,0,0]
        merge(nums1, 3, [2,5,6], 3)
        self.assertEqual(nums1, [1,2,2,3,5,6])

    def test_example_2(self):
        nums1 = [1]
        merge(nums1, 1, [], 0)
        self.assertEqual(nums1, [1])

    def test_example_3(self):
        nums1 = [0]
        merge(nums1, 0, [1], 1)
        self.assertEqual(nums1, [1])

    def test_all_nums2_smaller(self):
        nums1 = [4,5,6,0,0,0]
        merge(nums1, 3, [1,2,3], 3)
        self.assertEqual(nums1, [1,2,3,4,5,6])

    def test_all_nums1_smaller(self):
        nums1 = [1,2,3,0,0,0]
        merge(nums1, 3, [4,5,6], 3)
        self.assertEqual(nums1, [1,2,3,4,5,6])

    def test_duplicates(self):
        nums1 = [1,2,2,0,0,0]
        merge(nums1, 3, [2,3,4], 3)
        self.assertEqual(nums1, [1,2,2,2,3,4])

    def test_single_element_each(self):
        nums1 = [2,0]
        merge(nums1, 1, [1], 1)
        self.assertEqual(nums1, [1,2])

if __name__ == '__main__':
    unittest.main()
