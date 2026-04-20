import unittest
from hw6 import bubble_sort, selection_sort, insertion_sort, merge

class SortingTestFactory:
    """This class provides methods to generate test cases for sorting algorithms."""
    def setUp(self, sorting_alg):
        """
        Set up the sorting algorithm for testing.
        Args:
            sorting_alg (function): The sorting algorithm to be tested.
        """
        self.sorting_alg = sorting_alg

    def test_merge(self):
        """ Test case for the merge function to verify that it correctly merges three sorted rows."""
        # Define the sorted rows to test
        matrix = [[1, 4, 7, 10], [2, 5, 8, 11],[3, 6, 9, 12]] 
        # Expected merged result
        expected_merged = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

        # Call the merge function
        self.assertEquals(expected_merged, merge(matrix[0],matrix[1],matrix[2]))

    def is_sorted(self, L):
        """ Check if a list is sorted. """
        return all(L[i] <= L[i + 1] for i in range(len(L) - 1))

    def test_empty(self):
        """tests using an empty list"""
        matrix = [[],[],[]]
        expected = ([], 0)
        self.assertEquals(self.sorting_alg(matrix), expected)
    
    def test_sorted(self):
        """tests using an already sorted list"""
        matrix = [[1,2,3,4,5,6,7,8,9,10], [1,2,3,4,5,6,7,8,9,10], [1,2,3,4,5,6,7,8,9,10]]
        expected = ([1,2,3,4,5,6,7,8,9,10], 0)
        self.assertEquals(self.sorting_alg(matrix), expected)
    
    def test_reverse_sorted(self):
        """tests uding a reversely sorted list"""
        matrix = [[10,9,8,7,6,5,4,3,2,1],[10,9,8,7,6,5,4,3,2,1],[10,9,8,7,6,5,4,3,2,1]]
        expected = ([1,2,3,4,5,6,7,8,9,10], 45)
        self.assertEquals(self.sorting_alg(matrix), expected)
    
    def test_random(self):
        """tests using a random list"""
        matrix = [[12, 45, 78, 32, 56, 91, 23, 65, 89, 10],[12, 45, 78, 32, 56, 91, 23, 65, 89, 10],[12, 45, 78, 32, 56, 91, 23, 65, 89, 10]]
        L, swaps = self.sorting_alg(matrix)
        self.assertTrue(self.is_sorted(L))
    


class TestBubble(SortingTestFactory, unittest.TestCase):
    """Test class for the bubble sort algorithm."""
    def setUp(self):
        """Set up the bubble sort algorithm for testing."""
        super().setUp(bubble_sort)



class TestInsertion(SortingTestFactory, unittest.TestCase):
    """testing insertion sorting method with various lists"""
    def setUp(self):
        """Set up the insertion sort algorithm for testing."""
        super().setUp(insertion_sort)



class TestSelection(SortingTestFactory, unittest.TestCase):
    """testing selection sorting method with various lists"""
    def setUp(self):
        """Set up the selection sort algorithm for testing."""
        super().setUp(selection_sort)

    def test_reverse_sorted(self):
        """tests uding a reversely sorted list"""
        matrix = [[10,9,8,7,6,5,4,3,2,1],[10,9,8,7,6,5,4,3,2,1],[10,9,8,7,6,5,4,3,2,1]]
        expected = ([1,2,3,4,5,6,7,8,9,10], 5)
        self.assertEquals(selection_sort(matrix), expected)
        
    def test_random(self):
        """tests using a random list"""
        matrix = [[12, 45, 78, 32, 56, 91, 23, 65, 89, 10],[12, 45, 78, 32, 56, 91, 23, 65, 89, 10],[12, 45, 78, 32, 56, 91, 23, 65, 89, 10]]
        expected = ([10, 12, 23, 32, 45, 56, 65, 78, 89, 91], 6)
        self.assertEquals(selection_sort(matrix), expected)




if __name__ == "__main__":
    unittest.main()
