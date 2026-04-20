from solve_puzzle import solve_puzzle as puzzle
import unittest

class TestSolvePuzzle(unittest.TestCase):
        def testClockwise(self):
                """Tests a board solveable using only CW moves"""
                L = [2, 3 ,1, 1, 4]
                self.assertTrue(puzzle(L))
        def testCounterClockwise(self):
                """Tests a board solveable using only CCW moves"""
                L = [1,4,1,1,2]
                self.assertTrue(puzzle(L))
        def testMixed(self):
                """Tests a board solveable using only a combination of CW and CCW moves"""
                L = [3,1,2,4,1,2,3,5,3,2,1,6]
                self.assertTrue(puzzle(L))
        def testUnsolveable(self):
                """Tests an unsolveable board"""
                L = [3,4,1,2,0] 
                self.assertFalse(puzzle(L))

unittest.main()