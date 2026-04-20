import unittest
from hw3 import generate_lists, find_common, find_common_efficient

class Testhw3(unittest.TestCase):
#class accessible random generated list and size
    @classmethod
    def setUpClass(cls):
        '''for easier testing purposes, using the same list for the random list to avoid repitition'''
        cls.size = 10
        cls.L1, cls.L2 = generate_lists(cls.size)
    @classmethod
    def tearDownClass(cls):
        '''for easier testing purposes'''
        del cls.L1, cls.L2, cls.size

#generate_lists() test
    def test_generate_lists_size(self):
        '''tests if the generated lists are of length size'''
        self.assertEqual(len(self.L1), self.size)
        self.assertEqual(len(self.L2), self.size)
    def test_generate_lists_unique(self):
        '''tests if the generated lists are of unique elements by comparing them to their respective sets'''
        L1_set = set(self.L1)
        L2_set = set(self.L2)
        self.assertTrue(len(L1_set),len(self.L1))
        self.assertTrue(len(L2_set), len(self.L2))

#find_common() tests
    def test_find_common_random(self):
        '''tests if the find_common returns an integer value with random generated lists'''
        self.assertIsInstance(find_common(self.L1, self.L2), int)
    def test_find_common_edge(self):
        '''tests if the find_common returns an integer value with edge case lists'''
        self.assertIsInstance(find_common([1,2,3,4,5],[6,7,8,9,10]), int)
        self.assertIsInstance(find_common([1,1,1,1,1],[1,1,1,1,1]), int)

#find_common_efficient() tests
    def test_find_common_efficient_random(self):
        '''tests if the find_common_efficient returns an integer value with random generated lists'''
        self.assertIsInstance(find_common_efficient(self.L1, self.L2), int)
    def test_find_common_efficient_edge(self):
        '''tests if the find_common returns an integer value with edge case lists'''
        self.assertIsInstance(find_common_efficient([1,2,3,4,5],[6,7,8,9,10]), int)
        self.assertIsInstance(find_common_efficient([1,1,1,1,1],[1,1,1,1,1]), int)



if __name__ == '__main__':
    unittest.main()

