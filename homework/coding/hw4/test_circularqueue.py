import unittest
from circularqueue import CircularQueue
from process import Process

class test_CQ(unittest.TestCase):
    '''testing circular queue implementation'''

    def test_init(self):
        '''testing setting up circular queue'''
        empty_list = []
        empty_CQ = CircularQueue(empty_list)

        p1 = Process('A')
        p2 = Process('B')
        p3 = Process('B')
        full_list = [p1, p2, p3]
        full_CQ = CircularQueue(full_list)

        self.assertEqual(len(empty_CQ), 0)
        self.assertEqual(len(full_CQ), 3)



    def test_add_process(self):
        '''testing adding process to empty and full list'''
        empty_list = []
        empty_CQ = CircularQueue(empty_list)

        p1 = Process('A')
        p2 = Process('B')
        p3 = Process('C')

        empty_CQ.add_process(p1)
        self.assertEqual(len(empty_CQ), 1)
        self.assertEqual(empty_CQ._head, p1)

        empty_CQ.add_process(p2)
        empty_CQ.add_process(p3)
        self.assertEqual(len(empty_CQ), 3)
        self.assertEqual(empty_CQ._head, p1)

        p4 = Process('D')
        p5 = Process('E')
        p6 = Process('F')
        empty_CQ.add_process(p4)
        empty_CQ.add_process(p5)
        empty_CQ.add_process(p6)
        self.assertEqual(len(empty_CQ), 6)
        self.assertEqual(empty_CQ._head, p1)



    def test_repr(self):
        '''testing string representation of queue'''
        p1 = Process('A')
        p2 = Process('B',200)
        p3 = Process('C',300)
        my_list = [p1,p2,p3]
        my_CQ = CircularQueue(my_list)
        print(repr(my_CQ))
        self.assertEqual(repr(my_CQ), 'CircularQueue(Process(A, 100), Process(B, 200), Process(C, 300))')



    def test_remove_process(self):
        '''testing removing from full queue at different points and from queue with only 1 process'''
        p1 = Process('A') #removed
        p2 = Process('B')
        p3 = Process('C') #removed
        p4 = Process('D')
        p5 = Process('E') #removed
        my_list = [p1,p2,p3,p4,p5]
        my_CQ = CircularQueue(my_list)
        self.assertEqual(my_CQ.remove_process(p3), p3)
        self.assertEqual(my_CQ.remove_process(p1), p1)
        self.assertEqual(my_CQ.remove_process(p5), p5)
        self.assertEqual(len(my_CQ), 2)
        self.assertEqual(my_CQ._head, p2)

        p6 = Process('F')
        single_L = [p6]
        single_CQ = CircularQueue(single_L)
        self.assertEqual(single_CQ.remove_process(p6), p6)
        self.assertEqual(len(single_CQ),0)
        self.assertEqual(single_CQ._head, None)



    def test_kill(self):
        '''testing kill method similar to remove process'''
        p1 = Process('A')
        p2 = Process('B')
        p3 = Process('C')
        my_list = [p1,p2,p3]
        my_CQ = CircularQueue(my_list)
        self.assertEqual(my_CQ.kill(p2.pid), p2)
        self.assertEqual(my_CQ._head, p1)
        self.assertEqual(len(my_CQ), 2)
        


unittest.main()
        



        