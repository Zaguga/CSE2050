from process import Process
import unittest

class TestProcess(unittest.TestCase):
    '''testing individual process nodes'''
    def test_init(self):
        '''testing process node setup'''
        p1 = Process('send_email')
        self.assertEqual(p1.pid, 'send_email')
        self.assertEqual(p1.cycles, 100)
        self.assertEqual(p1.link, None)
        self.assertEqual(p1.prev, None)
        p2 = Process('A', 400)
        self.assertEqual(p2.pid, 'A')
        self.assertEqual(p2.cycles, 400)
        self.assertEqual(p2.link, None)
        self.assertEqual(p2.prev, None)
        p3 = Process('send_email', 300)
        self.assertEqual(p1,p3)
        self.assertNotEqual(p1,p2)
        p3_string = 'Process(send_email, 300)'
        self.assertEqual(repr(p3), p3_string)


unittest.main()